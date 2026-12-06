+++
title = "IsUnitSwimming"
api_version = "101051"
category = "General"
+++

# IsUnitSwimming

Checks if the specified unit is swimming.

## Signature

```lua
IsUnitSwimming(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isSwimming | bool | True if the unit is swimming, false otherwise. |

## Example

```lua
local isSwimming = IsUnitSwimming("player")
