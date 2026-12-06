+++
title = "GetMatchTradingHouseItemNamesResult"
api_version = "101051"
category = "General"
+++

# GetMatchTradingHouseItemNamesResult

Retrieves the item name and hash for a specific result index within a trading house name match task.

## Signature

```lua
GetMatchTradingHouseItemNamesResult(*integer* _taskId_, *luaindex* _resultIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| taskId | integer | The ID of the trading house name match task. |
| resultIndex | luaindex | The index of the result to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemName | string | The name of the item. |
| itemNameHash | integer | The hash of the item name. |

## Example

```lua
local nameMatchId = 12345
local numResults = 5
for itemIndex = 1, numResults do
    local name, _ = GetMatchTradingHouseItemNamesResult(nameMatchId, itemIndex)
    print(name)
end
