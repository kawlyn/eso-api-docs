+++
title = "HashString"
api_version = "101051"
category = "General"
+++

# HashString

Returns a hash value for a given string, often used for caching or comparison.

## Signature

```lua
HashString(*string* _text_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| text | string | The string to hash. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hashValue | integer | The resulting hash value. |

## Example

```lua
local rawString = "Test String"
local hashKey = HashString(rawString)
