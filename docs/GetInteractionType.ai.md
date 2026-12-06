+++
title = "GetInteractionType"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetInteractionType

Returns the type of interaction the player is currently engaged in.

## Signature

```lua
GetInteractionType()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| interactType | InteractionType | The type of interaction the player is currently engaged in. |

## Example

```lua
local errorStyle = GetInteractionType() == INTERACTION_VENDOR and "bodyDescription" or "requirementFail"
