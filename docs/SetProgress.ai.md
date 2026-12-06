+++
title = "SetProgress"
api_version = "101051"
category = "General"
+++

# SetProgress

Sets the progress of a timeline or animation to a specific value.

## Signature

```lua
SetProgress(number progress)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| progress | number | The progress value to set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
self.fadeInAnimation:SetProgress(0.6)
