+++
title = "GetNumPlayerStatuses"
api_version = "101051"
category = "General"
+++

# GetNumPlayerStatuses

Returns the total number of player statuses available for selection.

## Signature

```lua
GetNumPlayerStatuses()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| | | |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numStatuses | integer | The total number of player statuses available. |

## Example

```lua
for i = 1, GetNumPlayerStatuses() do
    print("Status index: " .. i)
end
