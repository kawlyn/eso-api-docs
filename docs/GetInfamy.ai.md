+++
title = "GetInfamy"
api_version = "101051"
category = "General"
+++

# GetInfamy

Returns the player's current infamy value.

## Signature

```lua
function GetInfamy()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| infamy | integer | The player's current infamy value. |

## Example

```lua
local currentInfamy = GetInfamy()
print("Current infamy: " .. currentInfamy)
