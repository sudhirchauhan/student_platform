from io import BytesIO
from PIL import Image, ImageOps
from django import forms


class Upload(forms.Form):
    number = forms.IntegerField(widget=forms.HiddenInput)
    scan = forms.ImageField(
        required=False,
        label="Antwortblatt · JPEG oder PNG, bis 8 MB",
        widget=forms.FileInput(attrs={"accept": "image/jpeg,image/png"}),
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
            raise forms.ValidationError("Bitte alle Aufgaben beantworten oder ein Foto ergänzen.")
        return data

    def clean_scan(self):
        f = self.cleaned_data["scan"]
        if not f:
            return b""
        if (
            f.size > 8_000_000
            or f.image.format not in ("JPEG", "PNG")
            or f.image.width * f.image.height > 20000000
        ):
            raise forms.ValidationError(
                "Bitte JPEG oder PNG bis 8 MB und 20 Megapixel wählen."
            )
        try:
            image = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
            image.info.clear()
            out = BytesIO()
            image.save(out, "JPEG", quality=92)
            return out.getvalue()
        except (OSError, ValueError):
            raise forms.ValidationError("Bild nicht lesbar.")


class Transcript(forms.Form):
    def __init__(self, *args, questions, **kwargs):
        super().__init__(*args, **kwargs)
        for key, prompt in questions.items():
            self.fields[key] = forms.CharField(
                label=f"{key} · {prompt}",
                strip=False,
                max_length=3000,
                widget=forms.Textarea(attrs={"rows": 3, "spellcheck": "false"}),
            )
        self.fields["confirm"] = forms.BooleanField(
            label="Alle Antworten sind lesbar und wortgetreu übertragen."
        )


class Marking(forms.Form):
    def __init__(self, *args, rubric, override=False, **kwargs):
        super().__init__(*args, **kwargs)
        for key, criteria in rubric.items():
            self.fields[key] = forms.MultipleChoiceField(
                label=key,
                choices=list(enumerate(criteria)),
                widget=forms.CheckboxSelectMultiple,
                required=False,
            )
        self.fields["feedback"] = forms.CharField(
            label="Rückmeldung mit Textbeleg und Übungsauftrag",
            widget=forms.Textarea(attrs={"rows": 4}),
        )
        if override:
            self.fields["reason"] = forms.CharField(label="Grund für die Änderung")
