+++
title = "GetNumMapLocations"
api_version = "101051"
category = "General"
+++

# GetNumMapLocations

Returns the total number of map locations available.

## Signature

```lua
GetNumMapLocations()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numMapLocations | integer | The total number of map locations. |

## Example

```lua
for i = 1, GetNumMapLocations() do
    print("Processing location " .. i)
end
