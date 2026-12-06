+++
title = "SetEdgeTexture"
api_version = "101051"
category = "General"
+++

# SetEdgeTexture

Sets the edge texture for a control's background.

## Signature

```lua
SetEdgeTexture(string filename, integer edgeFileWidth, integer edgeFileHeight, layout_measurement cornerSize, integer edgeFilePadding)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| filename | string | The filename of the edge texture. |
| edgeFileWidth | integer | The width of the edge texture file. |
| edgeFileHeight | integer | The height of the edge texture file. |
| cornerSize | layout_measurement | The size of the corner texture. |
| edgeFilePadding | integer | The padding of the edge texture file. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
tooltipControl:GetNamedChild("BG"):SetEdgeTexture(borderTexture, edgeWidth, edgeHeight)
