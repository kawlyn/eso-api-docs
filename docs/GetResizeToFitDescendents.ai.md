+++
title = "GetResizeToFitDescendents"
api_version = "101051"
category = "General"
+++

# GetResizeToFitDescendents

Returns a boolean indicating whether the control resizes to fit its descendents.

## Signature

```lua
function GetResizeToFitDescendents()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| resizes | bool | Indicates whether the control resizes to fit its descendents. |

## Example

```lua
local resize = control:GetResizeToFitDescendents()
