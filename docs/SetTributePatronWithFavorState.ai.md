+++
title = "SetTributePatronWithFavorState"
api_version = "101051"
category = "General"
+++

# SetTributePatronWithFavorState

Sets the visual state of a patron tooltip based on the specified favor state.

## Signature

```lua
SetTributePatronWithFavorState(*integer* _patronId_, *[TributePatronPerspectiveFavorState|#TributePatronPerspectiveFavorState]* _highlightFavorState_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron to highlight. |
| highlightFavorState | [TributePatronPerspectiveFavorState|#TributePatronPerspectiveFavorState] | The favor state to apply to the patron. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
tooltipControl:SetTributePatronWithFavorState(patronData:GetId(), self.favorState)
