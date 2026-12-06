+++
title = "SetMirrorAlongY"
api_version = "101051"
category = "General"
+++

# SetMirrorAlongY

Sets whether the animation mirrors along the Y-axis.

## Signature

```lua
SetMirrorAlongY(bool mirroring)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mirroring | bool | Enables or disables mirroring along the Y-axis. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local animation = GetFirstAnimation()
animation:SetMirrorAlongY(true)
