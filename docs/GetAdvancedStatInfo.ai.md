+++
title = "GetAdvancedStatInfo"
api_version = "101051"
category = "General"
+++

# GetAdvancedStatInfo

Retrieves information about an advanced stat, including its type, display name, and descriptions for flat and percent values.

## Signature

```lua
GetAdvancedStatInfo(*integer* _categoryId_, *luaindex* _statIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryId | integer | None |
| statIndex | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| statType | [AdvancedStatDisplayType|#AdvancedStatDisplayType] | None |
| displayName | string | None |
| description | string | None |
| flatDescription | string | None |
| percentDescription | string | None |

## Example

```lua
for statIndex = 1, numStats do
    local statType, statDisplayName, description, flatValueDescription, percentValueDescription = GetAdvancedStatInfo(categoryId, statIndex)
end
