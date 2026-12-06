+++
title = "ClearAllNarrationQueues"
api_version = "101051"
category = "General"
+++

# ClearAllNarrationQueues

Clears all pending narration queues.

## Signature

```lua
ClearAllNarrationQueues()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ClearAllNarrationQueues()
AddPendingNarrationText(GetString(SI_SCREEN_NARRATION_LOADING_NARRATION))
