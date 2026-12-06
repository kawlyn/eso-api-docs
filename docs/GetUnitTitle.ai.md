+++
title = "GetUnitTitle"
api_version = "101051"
category = "General"
+++

# GetUnitTitle

Returns the title string associated with the specified unit tag.

## Signature

```lua
GetUnitTitle(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| title | string | The title string for the unit. |

## Example

```lua
local title = GetUnitTitle(unitTag)
