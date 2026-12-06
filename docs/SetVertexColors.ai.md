+++
title = "SetVertexColors"
api_version = "101051"
category = "General"
+++

# SetVertexColors

Sets the color values for specific vertices of a texture control.

## Signature

```lua
SetVertexColors(*integer* _vertexPoints_, *number* _red_, *number* _green_, *number* _blue_, *number* _alpha_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| vertexPoints | integer | The specific vertex points to color. Call sites use constants such as `VERTEX_POINTS_TOPLEFT`. |
| red | number | The red color component (0.0 to 1.0). |
| green | number | The green color component (0.0 to 1.0). |
| blue | number | The blue color component (0.0 to 1.0). |
| alpha | number | The alpha transparency component (0.0 to 1.0). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local texture = CONTROL:GetNamedChild("Texture")
texture:SetVertexColors(VERTEX_POINTS_TOPLEFT, 1, 1, 1, 1)
