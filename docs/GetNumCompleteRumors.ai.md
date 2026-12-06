+++
title = "GetNumCompleteRumors"
api_version = "101051"
category = "General"
+++

# GetNumCompleteRumors

Returns the number of completed rumors in the quest journal.

## Signature

```lua
GetNumCompleteRumors()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRumors | integer | The number of completed rumors. |

## Example

```lua
if GetNumCompleteRumors() > 0 then
    -- Display the completed rumors category
end
