+++
title = "GetItemStyleName"
api_version = "101051"
category = "General"
+++

# GetItemStyleName

Returns the localized name of the item style associated with the specified style ID.

## Signature

```lua
GetItemStyleName(*integer* _styleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| styleId | integer | The ID of the item style. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| styleName | string | The localized name of the item style. |

## Example

```lua
local styleName = GetItemStyleName(123)
print(styleName)
