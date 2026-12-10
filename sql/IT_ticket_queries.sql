/*

PROJECT:
IT Support Ticket Intelligence & Resolution System

WEEK:
Week 1 - Problem Framing, Data Audit and Text EDA

DATABASE:
ITSupportTicketAnalytics

TABLE:
dbo.it_support_tickets_cleaned

OBJECTIVE:
Perform SQL-based data auditing and exploratory analysis
on the IT support ticket dataset.

BUSINESS QUESTIONS:

Q1. How many tickets are present in the dataset?

Q2. What is the date range of the tickets?

Q3. Are there duplicate ticket IDs?

Q4. Which columns contain missing values?

Q5. Which ticket categories receive the most requests?

Q6. Which products and support channels receive
    the most tickets?

Q7. How does ticket volume change over time?

Q8. What is the average ticket resolution time?

Q9. How does ticket volume vary by priority
    and department?

Q10. Are there data-quality issues that could affect
     future Machine Learning models?

TOOLS:
Microsoft SQL Server Management Studio (SSMS)

*/

/*
Section 1: DATABASE VERIFICATION

QUESTION:
Are we connected to the correct database?

*/

USE ITSupportTicketAnalytics;
GO

-- Verify the currently selected database.

SELECT
    DB_NAME() AS Current_Database;
GO

/*
 Section 2: TABLE VERIFICATION

QUESTION:
Does our imported ticket table exist?

*/

-- Display the table name and schema.

SELECT
    TABLE_SCHEMA,
    TABLE_NAME
FROM INFORMATION_SCHEMA.TABLES
WHERE TABLE_TYPE = 'BASE TABLE';
GO

-- Q1: How many tickets are present in the dataset?

SELECT
    COUNT(*) AS Total_Tickets
FROM dbo.it_support_tickets_cleaned;
GO

/*
Q1. HOW MANY TICKETS ARE PRESENT IN THE DATASET?

Purpose:
Understand the total size of the ticket dataset.
*/

USE ITSupportTicketAnalytics;
GO

SELECT
    COUNT_BIG(*) AS Total_Tickets,

    COUNT(ticket_id) AS Non_Null_Ticket_IDs,

    COUNT(DISTINCT ticket_id) AS Unique_Ticket_IDs

FROM dbo.it_support_tickets_cleaned;
GO

/*
Q2. WHAT IS THE DATE RANGE OF THE TICKETS?

Purpose:
Identify the earliest and latest ticket creation dates
and understand the time coverage of the dataset.
*/

SELECT

    MIN(created_at) AS Earliest_Ticket_Date,

    MAX(created_at) AS Latest_Ticket_Date,

    COUNT_BIG(*) AS Total_Tickets,

    COUNT(created_at) AS Tickets_With_Created_Date,

    SUM(
        CASE
            WHEN created_at IS NULL THEN 1
            ELSE 0
        END
    ) AS Missing_Created_Dates,

    DATEDIFF(
        DAY,
        MIN(created_at),
        MAX(created_at)
    ) AS Dataset_Date_Range_Days

FROM dbo.it_support_tickets_cleaned;
GO

/*
Q3. ARE THERE DUPLICATE TICKET IDS?

Purpose:
Find duplicate identifiers and quantify duplicate records.
*/

-- Find all duplicated ticket IDs.

SELECT
    ticket_id,
    COUNT_BIG(*) AS Occurrences

FROM dbo.it_support_tickets_cleaned

GROUP BY ticket_id

HAVING COUNT_BIG(*) > 1

ORDER BY Occurrences DESC;
GO


-- Count the number of duplicated ticket ID groups.

WITH Duplicate_Tickets AS
(
    SELECT
        ticket_id,
        COUNT_BIG(*) AS Occurrences

    FROM dbo.it_support_tickets_cleaned

    GROUP BY ticket_id

    HAVING COUNT_BIG(*) > 1
)

SELECT
    COUNT_BIG(*) AS Duplicate_ID_Groups,

    SUM(Occurrences) AS Rows_In_Duplicate_Groups,

    SUM(Occurrences - 1) AS Extra_Duplicate_Rows

FROM Duplicate_Tickets;
GO

/*
Q4. WHICH COLUMNS CONTAIN MISSING VALUES?

Purpose:
Generate a column-wise missing-value report.

For text columns:
NULL, empty string and whitespace-only values are counted.

For other columns:
NULL values are counted.
*/

DECLARE @MissingSQL NVARCHAR(MAX);

SELECT
    @MissingSQL =
        STRING_AGG(
            CAST(
                N'
                SELECT
                    N''' + REPLACE(C.name, '''', '''''') + N''' AS Column_Name,

                    COUNT_BIG(*) AS Total_Rows,

                    SUM(
                        CASE
                            WHEN ' + QUOTENAME(C.name) + N' IS NULL
                            ' +
                            CASE
                                WHEN T.name IN
                                (
                                    'varchar', 'nvarchar',
                                    'char', 'nchar', 'text', 'ntext'
                                )
                                THEN N'
                                OR LTRIM(RTRIM(
                                    CONVERT(NVARCHAR(MAX), '
                                    + QUOTENAME(C.name) +
                                    N')
                                )) = N'''' '
                                ELSE N''
                            END
                            + N'
                            THEN CONVERT(BIGINT, 1)
                            ELSE CONVERT(BIGINT, 0)
                        END
                    ) AS Missing_Values

                FROM dbo.it_support_tickets_cleaned
                '
                AS NVARCHAR(MAX)
            ),
            N' UNION ALL '
        )
FROM sys.columns AS C
INNER JOIN sys.types AS T
    ON C.user_type_id = T.user_type_id
WHERE C.object_id =
    OBJECT_ID(N'dbo.it_support_tickets_cleaned');

SET @MissingSQL =
    N'SELECT *
      FROM (' + @MissingSQL + N') AS Missing_Report
      WHERE Missing_Values > 0
      ORDER BY Missing_Values DESC;';

EXEC sys.sp_executesql @MissingSQL;
GO

/*
Q5. WHICH TICKET CATEGORIES RECEIVE THE MOST REQUESTS?

Purpose:
Identify the most common support categories and their
percentage contribution to total ticket volume.
*/

SELECT

    category,

    COUNT_BIG(*) AS Total_Tickets,

    CAST(
        100.0 * COUNT_BIG(*)
        / NULLIF(
            SUM(COUNT_BIG(*)) OVER (),
            0
        )
        AS DECIMAL(10,2)
    ) AS Ticket_Percentage

FROM dbo.it_support_tickets_cleaned

GROUP BY category

ORDER BY Total_Tickets DESC;
GO

-- Which issue types are most frequently reported?

SELECT
    category,
    issue_type_id,
    COUNT_BIG(*) AS Total_Tickets

FROM dbo.it_support_tickets_cleaned

GROUP BY
    category,
    issue_type_id

ORDER BY
    Total_Tickets DESC;
GO

/*
Q6. WHICH PRODUCTS RECEIVE THE MOST TICKETS?
*/

SELECT

    product,

    COUNT_BIG(*) AS Total_Tickets

FROM dbo.it_support_tickets_cleaned

GROUP BY product

ORDER BY Total_Tickets DESC;
GO


/*
Q6B. WHICH SUPPORT CHANNELS RECEIVE THE MOST TICKETS?
*/

SELECT

    channel,

    COUNT_BIG(*) AS Total_Tickets

FROM dbo.it_support_tickets_cleaned

GROUP BY channel

ORDER BY Total_Tickets DESC;
GO


/*
ADDITIONAL ANALYSIS:
Which products generate the most tickets through each channel?
*/

SELECT

    product,

    channel,

    COUNT_BIG(*) AS Total_Tickets

FROM dbo.it_support_tickets_cleaned

GROUP BY
    product,
    channel

ORDER BY Total_Tickets DESC;
GO

/*
Q7. HOW DOES TICKET VOLUME CHANGE OVER TIME?

Purpose:
Analyze monthly ticket volume and month-over-month changes.
*/

WITH Monthly_Tickets AS
(
    SELECT

        DATEFROMPARTS(
            YEAR(created_at),
            MONTH(created_at),
            1
        ) AS Ticket_Month,

        COUNT_BIG(*) AS Total_Tickets

    FROM dbo.it_support_tickets_cleaned

    WHERE created_at IS NOT NULL

    GROUP BY
        YEAR(created_at),
        MONTH(created_at)
),

Monthly_Comparison AS
(
    SELECT

        Ticket_Month,

        Total_Tickets,

        LAG(Total_Tickets) OVER (
            ORDER BY Ticket_Month
        ) AS Previous_Month_Tickets

    FROM Monthly_Tickets
)

SELECT

    Ticket_Month,

    Total_Tickets,

    Previous_Month_Tickets,

    Total_Tickets - Previous_Month_Tickets
        AS Ticket_Volume_Change,

    CAST(
        100.0 *
        (Total_Tickets - Previous_Month_Tickets)
        / NULLIF(Previous_Month_Tickets, 0)
        AS DECIMAL(10,2)
    ) AS Month_Over_Month_Change_Percentage

FROM Monthly_Comparison

ORDER BY Ticket_Month;
GO

/*
Which five months have the highest ticket volume?
*/

SELECT TOP 5

    YEAR(created_at) AS Ticket_Year,

    MONTH(created_at) AS Ticket_Month,

    COUNT_BIG(*) AS Total_Tickets

FROM dbo.it_support_tickets_cleaned

WHERE created_at IS NOT NULL

GROUP BY
    YEAR(created_at),
    MONTH(created_at)

ORDER BY Total_Tickets DESC;
GO

/*
Q8. WHAT IS THE AVERAGE TICKET RESOLUTION TIME?

Purpose:
Understand available resolution-time values,
missing values, negative values and distributions.

IMPORTANT:
Confirm the unit and meaning of each field from the
dataset documentation before interpreting the averages.
*/

SELECT

    COUNT_BIG(*) AS Total_Tickets,

    COUNT(elapsed_created_to_resolved)
        AS Available_Resolution_Values,

    SUM(
        CASE
            WHEN elapsed_created_to_resolved IS NULL
            THEN 1 ELSE 0
        END
    ) AS Missing_Resolution_Values,

    SUM(
        CASE
            WHEN elapsed_created_to_resolved < 0
            THEN 1 ELSE 0
        END
    ) AS Negative_Resolution_Values,

    MIN(elapsed_created_to_resolved)
        AS Minimum_Elapsed_Value,

    MAX(elapsed_created_to_resolved)
        AS Maximum_Elapsed_Value,

    AVG(CAST(elapsed_created_to_resolved AS FLOAT))
        AS Average_Elapsed_Value

FROM dbo.it_support_tickets_cleaned;
GO

/*
Compare the four elapsed-time measures.
*/

SELECT

    COUNT_BIG(*) AS Total_Tickets,

    AVG(CAST(elapsed_created_to_resolved AS FLOAT))
        AS Average_Created_To_Resolved,

    AVG(CAST(elapsed_first_to_final_resolved AS FLOAT))
        AS Average_First_To_Final_Resolved,

    AVG(CAST(expected_resolution_hours AS FLOAT))
        AS Average_Expected_Resolution_Hours,

    AVG(CAST(timestamp_elapsed_hours AS FLOAT))
        AS Average_Timestamp_Elapsed_Hours

FROM dbo.it_support_tickets_cleaned;
GO

/*
Q9. HOW DOES TICKET VOLUME VARY BY PRIORITY AND DEPARTMENT?

Purpose:
Analyze ticket distribution across priority levels
and support departments.

The script detects common column names automatically.
*/

DECLARE @PriorityColumn SYSNAME;
DECLARE @DepartmentColumn SYSNAME;
DECLARE @SQL NVARCHAR(MAX);

-- Find the priority column.

SELECT TOP 1
    @PriorityColumn = COLUMN_NAME

FROM INFORMATION_SCHEMA.COLUMNS

WHERE TABLE_SCHEMA = 'dbo'
AND TABLE_NAME = 'it_support_tickets_cleaned'

AND LOWER(COLUMN_NAME) IN
(
    'priority',
    'priority_level',
    'ticket_priority'
)

ORDER BY
    CASE LOWER(COLUMN_NAME)
        WHEN 'priority' THEN 1
        WHEN 'ticket_priority' THEN 2
        WHEN 'priority_level' THEN 3
    END;


-- Find the department column.

SELECT TOP 1
    @DepartmentColumn = COLUMN_NAME

FROM INFORMATION_SCHEMA.COLUMNS

WHERE TABLE_SCHEMA = 'dbo'
AND TABLE_NAME = 'it_support_tickets_cleaned'

AND LOWER(COLUMN_NAME) IN
(
    'department',
    'department_name',
    'assigned_department',
    'support_department'
)

ORDER BY
    CASE LOWER(COLUMN_NAME)
        WHEN 'department' THEN 1
        WHEN 'department_name' THEN 2
        WHEN 'assigned_department' THEN 3
        WHEN 'support_department' THEN 4
    END;


-- Display the detected columns.

SELECT
    @PriorityColumn AS Detected_Priority_Column,
    @DepartmentColumn AS Detected_Department_Column;


-- Q9A. Ticket volume by priority.

IF @PriorityColumn IS NOT NULL
BEGIN

    SET @SQL =
        N'SELECT '
        + QUOTENAME(@PriorityColumn)
        + N' AS Priority,
        COUNT_BIG(*) AS Total_Tickets
        FROM dbo.it_support_tickets_cleaned
        GROUP BY '
        + QUOTENAME(@PriorityColumn)
        + N' ORDER BY Total_Tickets DESC;';

    EXEC sys.sp_executesql @SQL;

END
ELSE
BEGIN

    PRINT 'Priority column not found. Check your dataset schema.';

END;


-- Q9B. Ticket volume by department.

IF @DepartmentColumn IS NOT NULL
BEGIN

    SET @SQL =
        N'SELECT '
        + QUOTENAME(@DepartmentColumn)
        + N' AS Department,
        COUNT_BIG(*) AS Total_Tickets
        FROM dbo.it_support_tickets_cleaned
        GROUP BY '
        + QUOTENAME(@DepartmentColumn)
        + N' ORDER BY Total_Tickets DESC;';

    EXEC sys.sp_executesql @SQL;

END
ELSE
BEGIN

    PRINT 'Department column not found. Check your dataset schema.';

END;


-- Q9C. Average elapsed resolution value by priority.

IF @PriorityColumn IS NOT NULL
BEGIN

    SET @SQL =
        N'SELECT '
        + QUOTENAME(@PriorityColumn)
        + N' AS Priority,

        COUNT_BIG(*) AS Total_Tickets,

        COUNT(elapsed_created_to_resolved)
            AS Available_Resolution_Values,

        AVG(CAST(elapsed_created_to_resolved AS FLOAT))
            AS Average_Elapsed_Value

        FROM dbo.it_support_tickets_cleaned

        GROUP BY '
        + QUOTENAME(@PriorityColumn)

        + N' ORDER BY Average_Elapsed_Value DESC;';

    EXEC sys.sp_executesql @SQL;

END
ELSE
BEGIN

    PRINT 'Cannot analyze resolution time by priority until the priority column is identified.';

END;
GO

/*
Q10. DATA QUALITY AUDIT

Purpose:
Identify data-quality issues that could affect
future Machine Learning models.
*/

SELECT

    COUNT_BIG(*) AS Total_Rows,

    -- Missing target information

    SUM(
        CASE
            WHEN category IS NULL
              OR LTRIM(RTRIM(category)) = ''
            THEN 1 ELSE 0
        END
    ) AS Missing_Category,

    SUM(
        CASE
            WHEN issue_type_id IS NULL
              OR LTRIM(RTRIM(issue_type_id)) = ''
            THEN 1 ELSE 0
        END
    ) AS Missing_Issue_Type,

    -- Missing text information

    SUM(
        CASE
            WHEN issue_description IS NULL
              OR LTRIM(RTRIM(issue_description)) = ''
            THEN 1 ELSE 0
        END
    ) AS Missing_Issue_Description,

    -- Invalid date information

    SUM(
        CASE
            WHEN created_at IS NULL
            THEN 1 ELSE 0
        END
    ) AS Missing_Created_At,

    -- Invalid resolution values

    SUM(
        CASE
            WHEN elapsed_created_to_resolved < 0
            THEN 1 ELSE 0
        END
    ) AS Negative_Resolution_Time,

    -- Missing resolution information

    SUM(
        CASE
            WHEN elapsed_created_to_resolved IS NULL
            THEN 1 ELSE 0
        END
    ) AS Missing_Resolution_Time

FROM dbo.it_support_tickets_cleaned;
GO

/*
Check whether identical ticket IDs occur more than once.
*/

SELECT

    ticket_id,

    COUNT_BIG(*) AS Occurrences

FROM dbo.it_support_tickets_cleaned

GROUP BY ticket_id

HAVING COUNT_BIG(*) > 1

ORDER BY Occurrences DESC;
GO

/*
Question:
Are ticket descriptions unusually short or long?

Purpose:
Identify potentially poor text records before NLP preprocessing.
*/

SELECT

    COUNT_BIG(*) AS Total_Tickets,

    MIN(LEN(issue_description))
        AS Minimum_Description_Length,

    MAX(LEN(issue_description))
        AS Maximum_Description_Length,

    AVG(
        CAST(LEN(issue_description) AS FLOAT)
    ) AS Average_Description_Length,

    SUM(
        CASE
            WHEN LEN(LTRIM(RTRIM(issue_description))) < 5
            THEN 1 ELSE 0
        END
    ) AS Very_Short_Descriptions

FROM dbo.it_support_tickets_cleaned;
GO

/*
Question:
Are some categories heavily represented while others
have very few records?

Purpose:
Identify possible class imbalance before training
a ticket classification model.
*/

SELECT

    category,

    COUNT_BIG(*) AS Total_Tickets,

    CAST(
        100.0 * COUNT_BIG(*)
        / NULLIF(
            SUM(COUNT_BIG(*)) OVER (),
            0
        )
        AS DECIMAL(10,2)
    ) AS Category_Percentage

FROM dbo.it_support_tickets_cleaned

GROUP BY category

ORDER BY Total_Tickets DESC;
GO

/*
Question:
Are there unusually high or negative resolution values?

Purpose:
Identify possible errors or outliers for further investigation.
*/

SELECT TOP 100

    ticket_id,

    elapsed_created_to_resolved

FROM dbo.it_support_tickets_cleaned

WHERE elapsed_created_to_resolved < 0
   OR elapsed_created_to_resolved IS NULL

ORDER BY ticket_id;
GO

/*
Q11. Which regions generate the highest number of tickets?

Business purpose:
Identify regions with the highest support demand.
*/

SELECT
    region,
    COUNT_BIG(*) AS Total_Tickets,

    CAST(
        100.0 * COUNT_BIG(*)
        / SUM(COUNT_BIG(*)) OVER ()
        AS DECIMAL(10,2)
    ) AS Ticket_Percentage

FROM dbo.it_support_tickets_cleaned

GROUP BY region

ORDER BY Total_Tickets DESC;
GO

/*
Q12. Which languages are most common in support tickets?
*/

SELECT
    language,
    COUNT_BIG(*) AS Total_Tickets,

    DENSE_RANK() OVER (
        ORDER BY COUNT_BIG(*) DESC
    ) AS Language_Rank

FROM dbo.it_support_tickets_cleaned

GROUP BY language

ORDER BY Language_Rank;
GO

/*
Q13. Which products have the greatest issue diversity?
*/

SELECT
    product,

    COUNT_BIG(*) AS Total_Tickets,

    COUNT(DISTINCT category) AS Unique_Categories

FROM dbo.it_support_tickets_cleaned

GROUP BY product

ORDER BY Unique_Categories DESC, Total_Tickets DESC;
GO

/*
Q14. What is each channel's contribution within a region?
*/

WITH Region_Channel AS
(
    SELECT
        region,
        channel,
        COUNT_BIG(*) AS Total_Tickets

    FROM dbo.it_support_tickets_cleaned

    GROUP BY region, channel
)

SELECT
    region,
    channel,
    Total_Tickets,

    CAST(
        100.0 * Total_Tickets
        / SUM(Total_Tickets) OVER (
            PARTITION BY region
        )
        AS DECIMAL(10,2)
    ) AS Region_Channel_Percentage

FROM Region_Channel

ORDER BY region, Total_Tickets DESC;
GO

/*
Q15. Find the top three ticket categories in each region.
*/

WITH Regional_Categories AS
(
    SELECT
        region,
        category,
        COUNT_BIG(*) AS Total_Tickets

    FROM dbo.it_support_tickets_cleaned

    GROUP BY region, category
),

Ranked_Categories AS
(
    SELECT
        region,
        category,
        Total_Tickets,

        ROW_NUMBER() OVER (
            PARTITION BY region
            ORDER BY Total_Tickets DESC, category
        ) AS Category_Rank

    FROM Regional_Categories
)

SELECT
    region,
    category,
    Total_Tickets,
    Category_Rank

FROM Ranked_Categories

WHERE Category_Rank <= 3

ORDER BY region, Category_Rank;
GO

/*
Q16. On which days are customers creating the most tickets?
*/

SELECT
    DATENAME(WEEKDAY, created_at) AS Day_Name,

    COUNT_BIG(*) AS Total_Tickets

FROM dbo.it_support_tickets_cleaned

WHERE created_at IS NOT NULL

GROUP BY DATENAME(WEEKDAY, created_at)

ORDER BY Total_Tickets DESC;
GO

/*
Q17. During which hours do customers create the most tickets?
*/

SELECT
    DATEPART(HOUR, created_at) AS Ticket_Hour,

    COUNT_BIG(*) AS Total_Tickets

FROM dbo.it_support_tickets_cleaned

WHERE created_at IS NOT NULL

GROUP BY DATEPART(HOUR, created_at)

ORDER BY Total_Tickets DESC;
GO

/*
Q18. What is the annual ticket volume?
*/

SELECT
    YEAR(created_at) AS Ticket_Year,

    COUNT_BIG(*) AS Total_Tickets

FROM dbo.it_support_tickets_cleaned

WHERE created_at IS NOT NULL

GROUP BY YEAR(created_at)

ORDER BY Ticket_Year;
GO

/*
Q19. Which products have the highest average elapsed resolution value?
*/

SELECT
    product,

    COUNT_BIG(*) AS Total_Tickets,

    COUNT(elapsed_created_to_resolved)
        AS Available_Resolution_Values,

    AVG(
        CAST(elapsed_created_to_resolved AS FLOAT)
    ) AS Average_Elapsed_Value

FROM dbo.it_support_tickets_cleaned

WHERE elapsed_created_to_resolved IS NOT NULL

GROUP BY product

HAVING COUNT(elapsed_created_to_resolved) >= 10

ORDER BY Average_Elapsed_Value DESC;
GO

/*
Q20. Compare elapsed resolution values across ticket categories.
*/

SELECT
    category,

    COUNT_BIG(*) AS Total_Tickets,

    AVG(
        CAST(elapsed_created_to_resolved AS FLOAT)
    ) AS Average_Elapsed_Value,

    MIN(elapsed_created_to_resolved)
        AS Minimum_Elapsed_Value,

    MAX(elapsed_created_to_resolved)
        AS Maximum_Elapsed_Value

FROM dbo.it_support_tickets_cleaned

WHERE elapsed_created_to_resolved IS NOT NULL

GROUP BY category

ORDER BY Average_Elapsed_Value DESC;
GO