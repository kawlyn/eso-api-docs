+++
title = "GetTributePatronMechanicsText"
api_version = "101051"
category = "General"
+++

# GetTributePatronMechanicsText

Returns the mechanics text for a specific patron based on the given favor state.

## Signature

```lua
GetTributePatronMechanicsText(*integer* _patronId_, *[TributePatronPerspectiveFavorState|#TributePatronPerspectiveFavorState]* _favorState_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |
| favorState | [TributePatronPerspectiveFavorState|#TributePatronPerspectiveFavorState] | The favor state perspective. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mechanicsText | string | The mechanics text for the patron. |

## Example

```lua
local mechanicsText = GetTributePatronMechanicsText(12345, TRIBUTE_PATRON_PERSPECTIVE_FAVOR_STATE_CURRENT)
