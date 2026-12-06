+++
title = "NumberToId64"
api_version = "101051"
category = "General"
+++

# NumberToId64

Converts a 53-bit integer to a 64-bit identifier and indicates if precision was lost.

## Signature

```lua
NumberToId64(*integer53* _number_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| number | integer53 | The 53-bit integer value to convert. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| id | id64 | The resulting 64-bit identifier. |
| lostPrecisionUseStringToId64 | bool | Indicates if the input number lost precision during conversion. |

## Example

No examples found in call sites.
