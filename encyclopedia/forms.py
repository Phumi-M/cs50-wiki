from django import forms

class NewEntryForm(forms.Form):
    title = forms.CharField(
        label="Title", 
        max_length=100, 
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    content = forms.CharField(
        label="Markdown Content", 
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 10})
    )

class EditEntryForm(forms.Form):
    title = forms.CharField(widget=forms.HiddenInput()) 
    content = forms.CharField(
        label="Markdown Content", 
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 10})
    )