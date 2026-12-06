+++
title = "GetUnitPowerInfo"
api_version = "101051"
category = "General"
+++

# GetUnitPowerInfo

Returns power information for a specific unit and power pool index.

## Signature

```lua
GetUnitPowerInfo(string unitTag, luaindex poolIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to query. |
| poolIndex | luaindex | The power pool index to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| type | integer:nilable | The power type. |
| current | integer | The current power value. |
| max | integer | The maximum power value. |
| effectiveMax | integer | The effective maximum power value. |

## Example

```lua
local powerType, cur, max = GetUnitPowerInfo("player", 1)
