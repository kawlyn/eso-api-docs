+++
title = "GetConsolidatedSmithingItemSetIdByIndex"
api_version = "101051"
category = "General"
+++

# GetConsolidatedSmithingItemSetIdByIndex

Retrieves the item set ID for a consolidated smithing item set at a specific index.

## Signature

```lua
GetConsolidatedSmithingItemSetIdByIndex(luaindex setIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| setIndex | luaindex | The index of the consolidated smithing item set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSetId | integer | The item set ID associated with the given index. |

## Example

```lua
local itemSetId = GetConsolidatedSmithingItemSetIdByIndex(1)
