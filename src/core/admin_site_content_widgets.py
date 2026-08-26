from django.forms import CheckboxInput, ClearableFileInput, Textarea, TextInput

READABLE_INPUT_CLASSES = (
    'bg-base-900 text-base-100 border-base-700 placeholder-base-400 '
    'rounded-default w-full px-3 py-2'
)


class CmsTextInput(TextInput):
    def __init__(self, attrs=None):
        base = {'class': READABLE_INPUT_CLASSES}
        if attrs:
            base.update(attrs)
        super().__init__(attrs=base)


class CmsTextarea(Textarea):
    def __init__(self, attrs=None):
        base = {'class': READABLE_INPUT_CLASSES, 'rows': 3}
        if attrs:
            base.update(attrs)
        super().__init__(attrs=base)


class CmsCheckbox(CheckboxInput):
    pass


class CmsFileInput(ClearableFileInput):
    pass
