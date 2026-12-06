+++
title = "HousingEditorCreateItemFurnitureForPlacement"
api_version = "101051"
category = "General"
+++

# HousingEditorCreateItemFurnitureForPlacement

Attempts to create a furniture item for placement in the housing editor using the specified bag and slot index.

## Signature

```lua
HousingEditorCreateItemFurnitureForPlacement(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| success | bool | True if the furniture item was created for placement, false otherwise. |

## Example

```lua
local success = HousingEditorCreateItemFurnitureForPlacement(BAG_BACKPACK, 0)
