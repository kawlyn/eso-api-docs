+++
title = "GetNextZoneStoryZoneId"
api_version = "101051"
category = "General"
+++

# GetNextZoneStoryZoneId

Retrieves the ID of the next zone story zone in the sequence after the specified zone ID.

## Signature

```lua
GetNextZoneStoryZoneId(*integer:nilable* _lastZoneId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastZoneId | integer:nilable | The ID of the last zone story zone to find the next one. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextZoneId | integer:nilable | The ID of the next zone story zone in the sequence. |

## Example

```lua
local nextZoneId = GetNextZoneStoryZoneId(lastZoneId)
