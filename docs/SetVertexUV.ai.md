+++
title = "SetVertexUV"
api_version = "101051"
category = "General"
+++

# SetVertexUV

Sets the UV coordinates for a specific vertex of a control.

## Signature

```lua
SetVertexUV(*[VERTEX_POINTS|#VERTEX_POINTS]* _vertex_, *number* _u_, *number* _v_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| vertex | [VERTEX_POINTS|#VERTEX_POINTS] | Sets the specific vertex point. |
| u | number | The U coordinate value. |
| v | number | The V coordinate value. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
control:SetVertexUV(VERTEX_POINTS_TOPLEFT, 0.5, 0.5)
control:SetVertexUV(VERTEX_POINTS_BOTTOMRIGHT, 0.0, 0.0)
