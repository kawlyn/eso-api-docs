+++
title = "GetGroupFinderFilterPlaystyles"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderFilterPlaystyles

Retrieves the current playstyle filter flags for the group finder.

## Signature

```lua
GetGroupFinderFilterPlaystyles()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| playstyle | GroupFinderPlaystyle | The current playstyle filter flags. |

## Example

```lua
local playstyleFlags = GetGroupFinderFilterPlaystyles()
