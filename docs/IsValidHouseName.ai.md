+++
title = "IsValidHouseName"
api_version = "101051"
category = "General"
+++

# IsValidHouseName

Checks if the provided string is a valid house name and returns a violation code if the name is invalid.

## Signature

```lua
IsValidHouseName(*string* _houseName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseName | string | The name to validate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| violationCode | [NamingError|#NamingError] | A table containing the violation code if the name is invalid, or an empty table if the name is valid. |

## Example

```lua
local inputText = editControl:GetText()
if inputText then
    local violations = { IsValidHouseName(inputText) }
    if #violations == 0 then
        -- Name is valid
    end
end
