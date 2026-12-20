from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Row, Column, Field, HTML
from django.db import models
from django_summernote.widgets import SummernoteWidget
import uuid

class BaseModelForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):

        self.request = kwargs.pop('request', None)
        self.lock_values = kwargs.pop('lock_values', {})

        super().__init__(*args, **kwargs)

        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.form_class = 'form-horizontal'
        self.helper.label_class = 'col-md-3'
        self.helper.field_class = 'col-md-9'

        layout_rows = []
        fields = list(self.Meta.fields)

        fk_filters = getattr(self, 'foreignkey_filters', {})
        fk_lock = getattr(self, 'foreignkey_lock', {})

        for field_name in fields:

            field = self.fields[field_name]
            model_field = self._meta.model._meta.get_field(field_name)

            # ===== Placeholder automatic ho verbose_name =====
            placeholder_text = getattr(model_field, 'verbose_name', field.label).title()
            field.widget.attrs.update({'placeholder': placeholder_text})

            # ===== Processa Choices =====
            if model_field.choices:
                self.fields[field_name] = forms.ChoiceField(
                    choices=list(model_field.choices),
                    widget=forms.Select(attrs={
                        'class': 'form-select form-select-sm'
                    }),
                    label=field.label,
                    required=field.required,
                    initial=field.initial
                )
                field = self.fields[field_name]

            # ===== Widget Generator =====
            elif isinstance(model_field, models.CharField):
                field.widget = forms.TextInput(attrs={
                    'class': 'form-control form-control-sm',
                    'placeholder': placeholder_text,
                    'maxlength': model_field.max_length
                })

            elif isinstance(model_field, models.TextField):
                if field_name in getattr(self, 'summernote_fields', []):
                    field.widget = SummernoteWidget(
                        attrs={'class': 'form-control'}
                    )
                else:
                    field.widget = forms.Textarea(
                        attrs={
                            'class': 'form-control form-control-sm',
                            'rows': 3,
                            'placeholder': placeholder_text
                        }
                    )

            elif isinstance(model_field, models.IntegerField):
                field.widget = forms.NumberInput(attrs={
                    'class': 'form-control form-control-sm',
                    'placeholder': placeholder_text,
                    'step': '1'
                })

            elif isinstance(model_field, models.FloatField):
                field.widget = forms.NumberInput(attrs={
                    'class': 'form-control form-control-sm',
                    'step': '0.01',
                    'placeholder': placeholder_text
                })

            elif isinstance(model_field, models.DecimalField):
                field.widget = forms.NumberInput(attrs={
                    'class': 'form-control form-control-sm',
                    'step': '0.01',
                    'placeholder': placeholder_text
                })

            elif isinstance(model_field, models.DateField):
                field.widget = forms.DateInput(attrs={
                    'type': 'date',
                    'class': 'form-control form-control-sm',
                    'placeholder': placeholder_text
                })

            elif isinstance(model_field, models.DateTimeField):
                field.widget = forms.DateTimeInput(attrs={
                    'type': 'datetime-local',
                    'class': 'form-control form-control-sm',
                    'placeholder': placeholder_text
                })

            elif isinstance(model_field, models.TimeField):
                field.widget = forms.TimeInput(attrs={
                    'type': 'time',
                    'class': 'form-control form-control-sm',
                    'placeholder': placeholder_text
                })

            elif isinstance(model_field, models.DurationField):
                field.widget = forms.TextInput(attrs={
                    'type': 'time',
                    'min': '00:00:00',
                    'class': 'form-control form-control-sm',
                    'placeholder': placeholder_text
                })

            elif isinstance(model_field, models.BooleanField):
                field.widget = forms.CheckboxInput(attrs={
                    'class': 'form-check-input'
                })

            elif isinstance(model_field, models.NullBooleanField):
                field.widget = forms.NullBooleanSelect(attrs={
                    'class': 'form-select form-select-sm'
                })

            # ===== File and Image Fields =====
            elif isinstance(model_field, models.FileField):
                field.widget = forms.FileInput(attrs={
                    'class': 'form-control form-control-sm',
                    'accept': '*/*'
                })
                # Add clear checkbox if not required
                if not field.required:
                    field.widget = forms.ClearableFileInput(attrs={
                        'class': 'form-control form-control-sm'
                    })

            elif isinstance(model_field, models.ImageField):
                field.widget = forms.ClearableFileInput(attrs={
                    'class': 'form-control form-control-sm',
                    'accept': 'image/*'
                })

            # ===== Email Field =====
            elif isinstance(model_field, models.EmailField):
                field.widget = forms.EmailInput(attrs={
                    'class': 'form-control form-control-sm',
                    'type': 'email',
                    'placeholder': placeholder_text
                })

            # ===== URL Field =====
            elif isinstance(model_field, models.URLField):
                field.widget = forms.URLInput(attrs={
                    'class': 'form-control form-control-sm',
                    'type': 'url',
                    'placeholder': placeholder_text
                })

            # ===== UUID Field =====
            elif isinstance(model_field, models.UUIDField):
                field.widget = forms.TextInput(attrs={
                    'class': 'form-control form-control-sm',
                    'placeholder': placeholder_text,
                    'readonly': 'readonly' if model_field.editable is False else '',
                    'pattern': '[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}'
                })
                if not field.initial:
                    field.initial = str(uuid.uuid4())

            # ===== Slug Field =====
            elif isinstance(model_field, models.SlugField):
                field.widget = forms.TextInput(attrs={
                    'class': 'form-control form-control-sm',
                    'placeholder': placeholder_text,
                    'pattern': '[-a-zA-Z0-9_]+'
                })

            # ===== IP Address Field =====
            elif isinstance(model_field, models.GenericIPAddressField):
                field.widget = forms.TextInput(attrs={
                    'class': 'form-control form-control-sm',
                    'placeholder': placeholder_text
                })

            # ===== JSON Field (PostgreSQL) =====
            elif hasattr(models, 'JSONField') and isinstance(model_field, models.JSONField):
                field.widget = forms.Textarea(attrs={
                    'class': 'form-control form-control-sm',
                    'rows': 4,
                    'placeholder': 'JSON format: {"key": "value"}'
                })

            # ===== Array Field (PostgreSQL) =====
            elif hasattr(models, 'ArrayField') and isinstance(model_field, models.ArrayField):
                field.widget = forms.Textarea(attrs={
                    'class': 'form-control form-control-sm',
                    'rows': 3,
                    'placeholder': 'Enter values separated by comma'
                })

            # ===== ManyToMany Field =====
            elif isinstance(model_field, models.ManyToManyField):
                field.widget = forms.SelectMultiple(attrs={
                    'class': 'form-select form-select-sm select2-multiple'
                })
                field.help_text = f"Select {placeholder_text}"

            # ===== ForeignKey =====
            elif isinstance(model_field, models.ForeignKey):
                field.widget = forms.Select(
                    attrs={'class': 'form-select form-select-sm select2'}
                )

                queryset = field.queryset

                if field_name in fk_filters:
                    filters = {}
                    for lookup, value_key in fk_filters[field_name].items():
                        value = self.lock_values.get(value_key)
                        if value and value != value_key:
                            filters[lookup] = value
                    if filters:
                        queryset = queryset.filter(**filters)

                # lock configuration
                if field_name in fk_lock:
                    lock_conf = fk_lock[field_name]
                    value = self.lock_values.get(field_name)

                    if value:
                        queryset = queryset.filter(**{
                            lock_conf['lookup']: value
                        })

                        obj = queryset.first()
                        if obj:
                            field.initial = obj.pk
                            field.disabled = True

                field.queryset = queryset
                field.empty_label = f"Select {placeholder_text}"

            # ===== OneToOne Field =====
            elif isinstance(model_field, models.OneToOneField):
                field.widget = forms.Select(
                    attrs={'class': 'form-select form-select-sm select2'}
                )
                field.empty_label = f"Select {placeholder_text}"

            # ===== CommaSeparatedIntegerField (Django < 4.0) =====
            elif hasattr(models, 'CommaSeparatedIntegerField') and isinstance(model_field, models.CommaSeparatedIntegerField):
                field.widget = forms.TextInput(attrs={
                    'class': 'form-control form-control-sm',
                    'placeholder': 'e.g., 1,2,3,4,5'
                })

            # ===== Binary Field =====
            elif isinstance(model_field, models.BinaryField):
                field.widget = forms.ClearableFileInput(attrs={
                    'class': 'form-control form-control-sm'
                })

            layout_rows.append(
                Row(
                    Column(Field(field_name), css_class='col-md-12')
                )
            )

        layout_rows.append(
            HTML("""
                <div class="mt-3 d-flex justify-content-end">
                    <button type="submit" id="btn-asaun-edit" class="btn btn-sm me-2 btn-success">
                        <i class="fa fa-paper-plane"></i> {{btn}}
                    </button>
                    <button type="reset" id="btn-asaun-delete" onclick="history.back()" class="btn btn-sm btn-danger">
                        <i class="fa fa-share"></i> Cancel
                    </button>
                </div>
            """)
        )

        self.helper.layout = Layout(*layout_rows)