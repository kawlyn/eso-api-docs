+++
title = "GetNumBuffs"
api_version = "101051"
category = "General"
+++

# GetNumBuffs

Returns the number of active buffs on the specified unit.

## Signature

```lua
GetNumBuffs(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check for buffs. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numBuffs | integer | The number of active buffs. |

## Example

```lua
local numBuffs = GetNumBuffs("player")
