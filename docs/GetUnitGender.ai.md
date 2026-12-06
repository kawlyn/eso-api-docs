+++
title = "GetUnitGender"
api_version = "101051"
category = "General"
+++

# GetUnitGender

Returns the gender of the specified unit.

## Signature

```lua
GetUnitGender(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the unit whose gender is to be retrieved. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| gender | [Gender|#Gender] | The gender of the specified unit. |

## Example

```lua
local gender = GetUnitGender("player")
