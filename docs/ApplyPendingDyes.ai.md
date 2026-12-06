+++
title = "ApplyPendingDyes"
api_version = "101051"
category = "General"
+++

# ApplyPendingDyes

Applies the pending dye changes for the specified restyle mode.

## Signature

```lua
ApplyPendingDyes([RestyleMode|#RestyleMode] restyleMode)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| restyleMode | [RestyleMode|#RestyleMode] | The restyle mode to apply the dyes for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ApplyPendingDyes(RESTYLE_GAMEPAD:GetMode())
