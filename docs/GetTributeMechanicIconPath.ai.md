+++
title = "GetTributeMechanicIconPath"
api_version = "101051"
category = "General"
+++

# GetTributeMechanicIconPath

Returns the texture path for a tribute mechanic icon based on the provided mechanic type and parameters.

## Signature

```lua
GetTributeMechanicIconPath(mechanicType, param1, param2, param3)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mechanicType | [TributeMechanic|#TributeMechanic] | The type of tribute mechanic. |
| param1 | integer | Generic integer parameter. |
| param2 | integer | Generic integer parameter. |
| param3 | integer | Generic integer parameter. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| iconPath | string | The texture path for the mechanic icon. |

## Example

```lua
local iconPath = GetTributeMechanicIconPath(TRIBUTE_MECHANIC_TYPE, 1, 2, 3)
