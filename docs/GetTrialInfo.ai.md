+++
title = "GetTrialInfo"
api_version = "101051"
category = "General"
+++

# GetTrialInfo

Retrieves information about the current trial account, including the account type ID, title, description, and version.

## Signature

```lua
GetTrialInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| accountTypeId | integer | None |
| title | string | None |
| description | string | None |
| version | integer | None |

## Example

```lua
local accountTypeId, title, description = GetTrialInfo()
