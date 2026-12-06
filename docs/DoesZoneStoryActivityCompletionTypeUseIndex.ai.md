+++
title = "DoesZoneStoryActivityCompletionTypeUseIndex"
api_version = "101051"
category = "General"
+++

# DoesZoneStoryActivityCompletionTypeUseIndex

Checks if a specific zone story completion type requires an index to retrieve details or layout tooltips.

## Signature

```lua
DoesZoneStoryActivityCompletionTypeUseIndex(zoneCompletionType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneCompletionType | ZoneCompletionType | The type of zone story completion to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| doesUseIndex | bool | `true` if the completion type requires an index, `false` otherwise. |

## Example

```lua
if DoesZoneStoryActivityCompletionTypeUseIndex(completionType) then
    -- Logic for index-based retrieval
else
    -- Logic for non-index-based retrieval
end
