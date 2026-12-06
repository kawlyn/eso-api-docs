+++
title = "GetNumObjectives"
api_version = "101051"
category = "General"
+++

# GetNumObjectives

Returns the total number of objectives available in the current context.

## Signature

```lua
GetNumObjectives()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| num | integer | Returns the total number of objectives. |

## Example

```lua
for i = 1, GetNumObjectives() do
    -- Iterate through objectives
end
