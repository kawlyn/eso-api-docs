+++
title = "ClearPreviewingOutfitIndexInPreviewCollection"
api_version = "101051"
category = "General"
+++

# ClearPreviewingOutfitIndexInPreviewCollection

Clears the currently previewed outfit index when the outfit preview is reset.

## Signature

```lua
ClearPreviewingOutfitIndexInPreviewCollection()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
function ZO_ItemPreview_Shared:ResetOutfitPreview()
    if self.currentPreviewType == ZO_ITEM_PREVIEW_OUTFIT then
        self:ResetCurrentPreviewObject()
        ClearPreviewingOutfitIndexInPreviewCollection()
    end
end
