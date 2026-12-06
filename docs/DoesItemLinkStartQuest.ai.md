+++
title = "DoesItemLinkStartQuest"
api_version = "101051"
category = "General"
+++

# DoesItemLinkStartQuest

Checks if the provided item link starts a quest.

## Signature

```lua
DoesItemLinkStartQuest(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| startsQuest | bool | True if the item link starts a quest, false otherwise. |

## Example

```lua
if DoesItemLinkStartQuest(itemLink) then
    print("This item starts a quest.")
end
