+++
title = "HousingEditorPreviewTemplate"
api_version = "101051"
category = "General"
+++

# HousingEditorPreviewTemplate

Triggers the preview of a specific housing template in the housing editor.

## Signature

```lua
HousingEditorPreviewTemplate(*integer* _houseTemplateId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseTemplateId | integer | The ID of the housing template to preview. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
HousingEditorPreviewTemplate(self.houseTemplateIdToPreview)
