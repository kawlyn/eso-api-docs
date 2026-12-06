+++
title = "GetZoneStoriesHelpIndices"
api_version = "101051"
category = "General"
+++

# GetZoneStoriesHelpIndices

Returns the help category and help indices for zone stories.

## Signature

```lua
GetZoneStoriesHelpIndices()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| helpCategoryIndex | luaindex:nilable | The help category index. |
| helpIndex | luaindex:nilable | The help index. |

## Example

```lua
local helpCategoryIndex, helpIndex = GetZoneStoriesHelpIndices()
if helpCategoryIndex ~= nil then
    -- Logic to handle help indices
end
