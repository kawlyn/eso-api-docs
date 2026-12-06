+++
title = "IsPlayerAllowedToOpenCrownCrates"
api_version = "101051"
category = "General"
+++

# IsPlayerAllowedToOpenCrownCrates

Checks if the player is allowed to open Crown Crates and returns an error string ID if access is denied.

## Signature

```lua
IsPlayerAllowedToOpenCrownCrates()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isAllowed | bool | Indicates whether the player is allowed to open Crown Crates. |
| errorStringId | integer | The string ID of the error message to display if access is denied. |

## Example

```lua
local isAllowed, errorStringId = IsPlayerAllowedToOpenCrownCrates()
return isAllowed, GetString(errorStringId)
