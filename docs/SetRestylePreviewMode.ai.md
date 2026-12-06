+++
title = "SetRestylePreviewMode"
api_version = "101051"
category = "General"
+++

# SetRestylePreviewMode

Updates the preview mode for the restyle interface to the specified restyle mode.

## Signature

```lua
SetRestylePreviewMode(*[RestyleMode|#RestyleMode]* _restyleMode_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| restyleMode | RestyleMode | The restyle mode to set for the preview. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetRestylePreviewMode(RESTYLE_MODE_WEAPON)
