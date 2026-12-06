+++
title = "EndPendingInteraction"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# EndPendingInteraction

Ends a pending interaction, typically called after explicitly ending specific interaction types or when a pending state is detected.

## Signature

```lua
EndPendingInteraction()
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
EndInteraction(INTERACTION_FISH)
EndInteraction(INTERACTION_HARVEST)
EndInteraction(INTERACTION_SIEGE)
EndPendingInteraction()
