+++
title = "IsInteractionUsingInteractCamera"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsInteractionUsingInteractCamera

Returns true if the current interaction is using the interact camera.

## Signature

```lua
IsInteractionUsingInteractCamera()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| enabled | bool | true if the current interaction is using the interact camera |

## Example

```lua
local isPreviewEnabled = GetInteractionType() ~= INTERACTION_NONE and not IsInteractionUsingInteractCamera()
