from django.utils.translation import get_language
from django.utils.html import format_html
from django.utils.translation import gettext as _
import re
from io import BytesIO
import pypdfium2 as pdf
from PIL import Image, ImageOps
from django import forms


def suggestions(text, questions):
    # Only explicit answer labels are safe to associate with a question.
    labels = "|".join(map(re.escape, questions))
    parts = re.split(rf"(?m)^[ \t]*({labels})(?:[.:)]|[ \t]+)[ \t]*", text)
    pairs = list(zip(parts[1::2], parts[2::2]))
    return {
        k: v.strip() for k, v in pairs if parts[1::2].count(k) == 1 and len(v) <= 3000
    }


class Upload(forms.Form):
    number = forms.IntegerField(widget=forms.HiddenInput)
    scan = forms.FileField(
        required=False,
        label="Antwortblatt · PDF, JPEG oder PNG bis 8 MB",
        widget=forms.FileInput(
            attrs={"accept": "application/pdf,image/jpeg,image/png"}
        ),
    )
    ocr = forms.CharField(
        required=False,
        max_length=20000,
        strip=False,
        label="OCR-Text (optional)",
        help_text="Bei PDF wird die Textebene übernommen. Alternativ hier einfügen, je Antwort eine Zeile mit Aufgabennummer, z. B. R2: …",
        widget=forms.Textarea(attrs={"rows": 2, "spellcheck": "false"}),
    )

    def __init__(self, *args, questions, **kwargs):
        super().__init__(*args, **kwargs)
        self.questions = questions
        for key, prompt in questions.items():
            self.fields[key] = forms.CharField(
                label=f"{key} · {prompt}", required=False, strip=False,
                max_length=3000,
                widget=forms.Textarea(attrs={"rows": 2, "spellcheck": "false"}),
            )

    def clean(self):
        data = super().clean()
        data["typed"] = {
            k: data[k] for k in self.questions if data.get(k, "").strip()
        }
        if not self.errors and not data["scan"] and len(data["typed"]) < len(self.questions):
            raise forms.ValidationError("Bitte alle Aufgaben beantworten oder eine Datei ergänzen.")
        return data

    def clean_scan(self):
        f = self.cleaned_data["scan"]
        self.embedded = ""
        if not f:
            return b""
        if f.size > 8000000:
            raise forms.ValidationError("Maximal 8 MB.")
        try:
            if f.read(5) == b"%PDF-":
                f.seek(0)
                original = f.read()
                with pdf.PdfDocument(original) as doc:
                    if not 1 <= len(doc) <= 12:
                        raise forms.ValidationError("Bitte 1 bis 12 Seiten einreichen.")
                    pages = []
                    for page in doc:
                        w, h = page.get_size()
                        if min(w, h) < 1 or max(w, h) > 10000:
                            raise forms.ValidationError("Ungültiges Seitenformat.")
                        pages.append(
                            page.get_textpage().get_text_bounded().replace("\x00", "")
                        )
                        if sum(map(len, pages)) + len(pages) - 1 > 20000:
                            raise forms.ValidationError("Zu viel Text im Dokument.")
                    self.embedded = "\n".join(pages)
                return original
            else:
                f.seek(0)
                source = Image.open(f, formats=["JPEG", "PNG"])
                if source.width * source.height > 20000000:
                    raise forms.ValidationError("Maximal 20 Megapixel.")
                image = ImageOps.exif_transpose(source).convert("RGB")
            image.info.clear()
            out = BytesIO()
            image.save(out, "JPEG", quality=92)
            return out.getvalue()
        except (
            OSError,
            ValueError,
            RuntimeError,
            Image.DecompressionBombError,
            pdf.PdfiumError,
        ):
            raise forms.ValidationError(
                "Datei nicht lesbar. Bitte PDF, JPEG oder PNG wählen."
            )


class Transcript(forms.Form):
    def __init__(self, *args, questions, **kwargs):
        super().__init__(*args, **kwargs)
        for key, prompt in questions.items():
            self.fields[key] = forms.CharField(
                label=f"{key} · {prompt}",
                strip=False,
                max_length=3000,
                widget=forms.Textarea(attrs={"rows": 2, "spellcheck": "false"}),
            )
        self.fields["confirm"] = forms.BooleanField(
            label=_("Alle Antworten sind lesbar und wortgetreu übertragen.")
        )


class Marking(forms.Form):
    def __init__(
        self,
        *args,
        rubric,
        points=None,
        prompts=None,
        guide_notes=None,
        answers=None,
        override=False,
        **kwargs,
    ):
        super().__init__(*args, **kwargs)
        for key, limit in (points or {}).items():
            self.fields[key] = forms.IntegerField(
                label=f"{key} · {prompts[key]} (0–{limit} P.)",
                min_value=0,
                max_value=limit,
            )
            if guide_notes:
                note = guide_notes[key]
                self.fields[key].help_text = format_html(
                    '<div class="anchor" lang="en">{}<blockquote lang="de">{}</blockquote>'
                    "<strong>Marking guide · Private</strong><br>{}</div>",
                    note["prompt"],
                    answers[key],
                    note["mark"],
                )
        for key, criteria in rubric.items():
            self.fields[key] = forms.MultipleChoiceField(
                label=key,
                choices=list(enumerate(criteria)),
                widget=forms.CheckboxSelectMultiple,
                required=False,
            )
        self.fields["feedback"] = forms.CharField(
            label=_("Rückmeldung mit Textbeleg und Übungsauftrag"),
            widget=forms.Textarea(attrs={"rows": 4}),
        )
        if guide_notes:
            self.fields["feedback"].help_text = (
                "Shared with the learner. Name one strength, cite a detail from the answer "
                "and give one concrete revision task. Keep the private key out of feedback."
                if get_language() == "en"
                else "Für das Kind sichtbar. Nenne eine Stärke, einen Beleg und einen konkreten Übungsauftrag. Keine Lösungen einfügen."
            )
        if override:
            self.fields["reason"] = forms.CharField(label=_("Grund für die Änderung"))
