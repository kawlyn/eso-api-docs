+++
title = "GetTributePatronPassiveMechanicText"
api_version = "101051"
category = "General"
+++

# GetTributePatronPassiveMechanicText

Returns the text string for a specific passive mechanic of a patron, optionally prepending an icon.

## Signature

```lua
GetTributePatronPassiveMechanicText(integer patronId, [TributePatronPerspectiveFavorState|#TributePatronPerspectiveFavorState] favorState, luaindex mechanicIndex, bool prependIcon)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |
| favorState | [TributePatronPerspectiveFavorState|#TributePatronPerspectiveFavorState] | The favor state of the patron. |
| mechanicIndex | luaindex | The index of the passive mechanic. |
| prependIcon | bool | Whether to prepend the mechanic icon to the text. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| passiveMechanicText | string | The text string for the passive mechanic. |

## Example

```lua
local text = GetTributePatronPassiveMechanicText(12345, TRIBUTE_PATRON_FAVOR_STATE_FAVOR, 1, true)
