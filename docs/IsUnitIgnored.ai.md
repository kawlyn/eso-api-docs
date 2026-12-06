+++
title = "IsUnitIgnored"
api_version = "101051"
category = "General"
+++

# IsUnitIgnored

Checks whether a specified unit is ignored by the player.

## Signature

```lua
IsUnitIgnored(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isIgnored | bool | True if the unit is ignored, false otherwise. |

## Example

```lua
local isIgnored = IsUnitIgnored("player")
