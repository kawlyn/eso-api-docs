+++
title = "GetNumGuildSpecificItems"
api_version = "101051"
category = "Guilds"
+++

# GetNumGuildSpecificItems

Returns the number of guild-specific items currently available in the trading house.

## Signature

```lua
GetNumGuildSpecificItems()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numItems | integer | The number of guild-specific items currently available in the trading house. |

## Example

```lua
local numItems = GetNumGuildSpecificItems()
for i = 1, numItems do
    local itemInfo = GetGuildSpecificItemInfo(i)
    print(itemInfo)
end
