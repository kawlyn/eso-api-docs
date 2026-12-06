+++
title = "GetNumHintsForPendingRumor"
api_version = "101051"
category = "General"
+++

# GetNumHintsForPendingRumor

Returns the number of hints associated with a specific pending rumor ID.

## Signature

```lua
GetNumHintsForPendingRumor(integer pendingRumorId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| pendingRumorId | integer | The ID of the pending rumor. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numHints | integer | The number of hints for the pending rumor. |

## Example

```lua
local numHints = GetNumHintsForPendingRumor(rumorId)
