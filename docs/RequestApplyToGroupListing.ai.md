+++
title = "RequestApplyToGroupListing"
api_version = "101051"
category = "Group & Instance"
+++

# RequestApplyToGroupListing

Sends an application to a group listing found in the group finder and returns the result of the attempt.

## Signature

```lua
RequestApplyToGroupListing(*luaindex* _listingIndex_, *string* _optionalMessage_, *integer:nilable* _inviteCode_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| listingIndex | luaindex | The index of the group listing to apply to. |
| optionalMessage | string | An optional message to include with the application. |
| inviteCode | integer:nilable | An optional integer invite code required by the group listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [GroupFinderActionResult|#GroupFinderActionResult] | The result of the application attempt. |

## Example

```lua
local listingIndex = 1
local optionalMessage = "Please let me join."
local inviteCode = 12345
local result = RequestApplyToGroupListing(listingIndex, optionalMessage, inviteCode)
