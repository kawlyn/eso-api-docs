+++
title = "GetStoreDefaultSortField"
api_version = "101051"
category = "General"
+++

# GetStoreDefaultSortField

Returns the default sort field used for the store interface.

## Signature

```lua
GetStoreDefaultSortField()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| defaultSortField | StoreDefaultSortField | The default sort field for the store. |

## Example

```lua
local defaultSortField = GetStoreDefaultSortField()
if defaultSortField == STORE_DEFAULT_SORT_FIELD_NAME then
    -- Logic for sorting by name
elseif defaultSortField == STORE_DEFAULT_SORT_FIELD_VALUE then
    -- Logic for sorting by value
end
