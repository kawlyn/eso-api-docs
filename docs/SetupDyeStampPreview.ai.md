+++
title = "SetupDyeStampPreview"
api_version = "101051"
category = "General"
+++

# SetupDyeStampPreview

Sets up the preview for a dye stamp using the specified bag and slot index.

## Signature

```lua
SetupDyeStampPreview(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetupDyeStampPreview(self.bagId, self.slotIndex)
