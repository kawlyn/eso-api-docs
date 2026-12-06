+++
title = "GetTributePatronStarterCardIdByIndex"
api_version = "101051"
category = "General"
+++

# GetTributePatronStarterCardIdByIndex

Returns the ID of a patron's starter card at the specified index.

## Signature

```lua
GetTributePatronStarterCardIdByIndex(integer patronId, luaindex cardIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |
| cardIndex | luaindex | The index of the starter card to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cardId | integer | The ID of the starter card at the specified index. |

## Example

```lua
local cardId = GetTributePatronStarterCardIdByIndex(12345, 1)
