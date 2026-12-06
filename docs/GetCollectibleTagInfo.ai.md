+++
title = "GetCollectibleTagInfo"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleTagInfo

Retrieves information about a specific tag associated with a collectible, including its description, category, and UI visibility flag.

## Signature

```lua
GetCollectibleTagInfo(*integer* _collectibleId_, *luaindex* _tagIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |
| tagIndex | luaindex | The index of the tag to retrieve information for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tagDescription | string | The description of the tag. |
| tagCategory | [ItemTagCategory|#ItemTagCategory] | The category of the tag. |
| hideInUi | bool | Whether the tag is hidden in the user interface. |

## Example

```lua
local collectibleId = 12345
local numTags = 3
for i = 1, numTags do
    local tagDescription, tagCategory, hideInUi = GetCollectibleTagInfo(collectibleId, i)
    if tagDescription ~= "" and not hideInUi then
        print(tagDescription)
    end
end
