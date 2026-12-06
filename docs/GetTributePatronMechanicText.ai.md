+++
title = "GetTributePatronMechanicText"
api_version = "101051"
category = "General"
+++

# GetTributePatronMechanicText

Returns the localized text string for a specific patron mechanic based on the provided favor state and mechanic index, optionally prepending an icon.

## Signature

```lua
GetTributePatronMechanicText(integer patronId, TributePatronPerspectiveFavorState favorState, luaindex mechanicIndex, bool prependIcon)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |
| favorState | [TributePatronPerspectiveFavorState|#TributePatronPerspectiveFavorState] | The favor state to query. |
| mechanicIndex | luaindex | The index of the mechanic. |
| prependIcon | bool | Whether to prepend the icon to the text. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mechanicText | string | The text string for the mechanic. |

## Example

```lua
local mechanicText = GetTributePatronMechanicText(patronId, TRIBUTE_PATRON_PERSPECTIVE_FAVOR_STATE_ACTIVE, 1, true)
