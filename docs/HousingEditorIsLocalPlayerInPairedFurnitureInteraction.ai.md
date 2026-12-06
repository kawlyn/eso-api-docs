+++
title = "HousingEditorIsLocalPlayerInPairedFurnitureInteraction"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# HousingEditorIsLocalPlayerInPairedFurnitureInteraction

Checks whether the local player is currently interacting with paired furniture in the housing editor.

## Signature

```lua
HousingEditorIsLocalPlayerInPairedFurnitureInteraction()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInteracting | bool | Returns `true` if the player is interacting with paired furniture, otherwise `false`. |

## Example

```lua
if HousingEditorIsLocalPlayerInPairedFurnitureInteraction() then
    HousingEditorEndLocalPlayerPairedFurnitureInteraction()
end
