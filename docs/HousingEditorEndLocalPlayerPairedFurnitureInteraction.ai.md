+++
title = "HousingEditorEndLocalPlayerPairedFurnitureInteraction"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# HousingEditorEndLocalPlayerPairedFurnitureInteraction

Ends the local player's interaction with paired furniture in the housing editor.

## Signature

```lua
HousingEditorEndLocalPlayerPairedFurnitureInteraction()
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
if HousingEditorIsLocalPlayerInPairedFurnitureInteraction() then
    HousingEditorEndLocalPlayerPairedFurnitureInteraction()
    return
end
