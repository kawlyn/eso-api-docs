+++
title = "IsValidCollectibleName"
api_version = "101051"
category = "Collectibles"
+++

# IsValidCollectibleName

Checks if a string is a valid name for a collectible and returns a violation code if the name is invalid.

## Signature

```lua
IsValidCollectibleName(*string* _collectibleName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleName | string | The name string to validate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| violationCode | [NamingError|#NamingError] | A table containing a NamingError if the name is invalid, or an empty table if valid. |

## Example

```lua
local violations = { IsValidCollectibleName(inputText) }
if #violations == 0 then
    RenameCollectible(dialog.data.collectibleId, inputText)
end
