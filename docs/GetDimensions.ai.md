+++
title = "GetDimensions"
api_version = "101051"
category = "General"
+++

# GetDimensions

Retrieves the width and height of a control or the GUI root.

## Signature

```lua
GetDimensions()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| width | number | The width of the control. |
| height | number | The height of the control. |

## Example

```lua
local guiWidth, guiHeight = GuiRoot:GetDimensions()
