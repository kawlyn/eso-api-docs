+++
title = "GetMaxTraits"
api_version = "101051"
category = "General"
+++

# GetMaxTraits

Returns the maximum number of traits for an item.

## Signature

```lua
GetMaxTraits()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxTraits | integer | The maximum number of traits for an item. |

## Example

```lua
for i = 1, GetMaxTraits() do
    print(i)
end
