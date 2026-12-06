+++
title = "GetQuestRewardItemLink"
api_version = "101051"
category = "General"
+++

# GetQuestRewardItemLink

Returns the item link string for a quest reward item at the specified index.

## Signature

```lua
GetQuestRewardItemLink(*luaindex* _rewardIndex_, *[LinkStyle|#LinkStyle]* _linkStyle_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardIndex | luaindex | Index of the reward item. |
| linkStyle | [LinkStyle|#LinkStyle] | Style of the link (optional). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link string. |

## Example

```lua
local itemLink = GetQuestRewardItemLink(1)
if itemLink and itemLink ~= "" then
    print(itemLink)
end
