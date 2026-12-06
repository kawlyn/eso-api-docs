+++
title = "EndInteraction"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# EndInteraction

Ends the current interaction of the specified type.

## Signature

```lua
EndInteraction(interactionType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| interactionType | integer | The type of interaction to end. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
EndInteraction(INTERACTION_LOOT)
EndInteraction(INTERACTION_VENDOR)
