+++
title = "GetNextGiftId"
api_version = "101051"
category = "General"
+++

# GetNextGiftId

Retrieves the next gift ID in a sequence based on the provided gift ID.

## Signature

```lua
GetNextGiftId(*id64:nilable* _lastGiftId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastGiftId | id64:nilable | The ID of the last gift to find the next one after. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextGiftId | id64:nilable | The ID of the next gift in the sequence. |

## Example

```lua
local nextGiftId = GetNextGiftId(lastGiftId)
