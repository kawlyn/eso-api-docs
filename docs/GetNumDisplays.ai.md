+++
title = "GetNumDisplays"
api_version = "101051"
category = "General"
+++

# GetNumDisplays

Returns the number of connected displays.

## Signature

```lua
GetNumDisplays()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numDisplays | integer | The number of connected displays. |

## Example

```lua
local numDisplays = GetNumDisplays()
InitializeDisplays(control, numDisplays)
