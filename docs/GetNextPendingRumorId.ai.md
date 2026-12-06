+++
title = "GetNextPendingRumorId"
api_version = "101051"
category = "General"
+++

# GetNextPendingRumorId

Returns the next pending rumor ID in the sequence.

## Signature

```lua
GetNextPendingRumorId(*integer:nilable* _lastPendingRumorId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastPendingRumorId | integer:nilable | The last pending rumor ID to search from. If nil, starts from the beginning. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextPendingRumorId | integer:nilable | The ID of the next pending rumor. Returns nil if no more rumors exist. |

## Example

No examples found in call sites.
