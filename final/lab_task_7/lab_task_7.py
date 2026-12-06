
{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": []
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "nmiQxp4DewX1"
      },
      "outputs": [],
      "source": [
        "import pandas as pd\n"
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "df = pd.read_excel(\"BanglaPSG-Grievance-Dataset.xlsx\")\n",
        "print(df)"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "VYTRDg_9fE-D",
        "outputId": "964ff018-348a-4f30-cbcd-0eb100285356"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "       No.                                     Grievance Text     Category  \\\n",
            "0        1        সরকারি হাসপাতাল গুলো এত অপরিষ্কার আর নোংরা।   Healthcare   \n",
            "1        2  মেডিসিন বিশেষজ্ঞ ডাঃ বসে না এসিস্ট্যান্ট দিয়ে ...   Healthcare   \n",
            "2        3  রূপগঞ্জে মানুষ মারার কারখানা ইউ এস-বাংলা হাসপাতাল   Healthcare   \n",
            "3        4  সরকারি হাসপাতালগুলোর সমস্ত টেস্টের মেশিন গুলো ...   Healthcare   \n",
            "4        5    সামান্য জ্বর আসলে এক হাজার নয়শত টাকার টেস্ট দয়   Healthcare   \n",
            "...    ...                                                ...          ...   \n",
            "6100  6101  বিদ্যুৎ বিল বারাই দিছেন আবার কারেন্ট থাকেনা শহ...  Electricity   \n",
            "6101  6102  কারিগরি ত্রুটির কারণে বিদ্যুৎ বিল না নিলেই তো হয়।  Electricity   \n",
            "6102  6103  বিদ্যুৎ থাকেই না বন্ধ হয়ে গেলেই কি না গেলেই ক...  Electricity   \n",
            "6103  6104      আশুলিয়া শুটিং বাড়িতে একেবারে কারেন্ট থাকে না।  Electricity   \n",
            "6104  6105  আশুলিয়ায় কারেন্ট খুবই খারাপ অবস্থা ষোলো-সতের...  Electricity   \n",
            "\n",
            "     Severity  \n",
            "0        High  \n",
            "1        High  \n",
            "2         Low  \n",
            "3      Medium  \n",
            "4         Low  \n",
            "...       ...  \n",
            "6100   Medium  \n",
            "6101      Low  \n",
            "6102      Low  \n",
            "6103   Medium  \n",
            "6104     High  \n",
            "\n",
            "[6105 rows x 4 columns]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "print(df.head(10))"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "Y2MSbkTxfV2k",
        "outputId": "1e1908c4-488d-4d21-e5a3-338f8dc40a41"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "   No.                                     Grievance Text     Category  \\\n",
            "0    1        সরকারি হাসপাতাল গুলো এত অপরিষ্কার আর নোংরা।   Healthcare   \n",
            "1    2  মেডিসিন বিশেষজ্ঞ ডাঃ বসে না এসিস্ট্যান্ট দিয়ে ...   Healthcare   \n",
            "2    3  রূপগঞ্জে মানুষ মারার কারখানা ইউ এস-বাংলা হাসপাতাল   Healthcare   \n",
            "3    4  সরকারি হাসপাতালগুলোর সমস্ত টেস্টের মেশিন গুলো ...   Healthcare   \n",
            "4    5    সামান্য জ্বর আসলে এক হাজার নয়শত টাকার টেস্ট দয়   Healthcare   \n",
            "5    6  বিদ্যুৎ নিয়ে কার ও কোন মাথাব্যথা নাই।। আগে ও ছ...  Electricity   \n",
            "6    7  মিটার কারা ক্রয় করে? কাদের লাভ?আপনারা কি জানেন...  Electricity   \n",
            "7    8  সবকিছু সমাধান একটাই প্রিপেইড মিটার স্থাপন করাব...  Electricity   \n",
            "8    9  বোর্ডের শোষণ থেকে মুক্তি চায় পল্লী বিদ্যুৎ + স...  Electricity   \n",
            "9   10  ভাইরে সবচেয়ে বড় চোর মিটার রিডার আমার উঠছে সাঁই...  Electricity   \n",
            "\n",
            "  Severity  \n",
            "0     High  \n",
            "1     High  \n",
            "2      Low  \n",
            "3   Medium  \n",
            "4      Low  \n",
            "5      Low  \n",
            "6     High  \n",
            "7   Medium  \n",
            "8      Low  \n",
            "9     High  \n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "print(\"shape :\",df.shape)"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "rUT4EPhWffKK",
        "outputId": "f62af98e-f4f0-45ca-e331-f702bbc5423a"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "shape : (6105, 4)\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "print (df.columns)"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "A1ICLChKf8M9",
        "outputId": "40da9f9f-5940-46e9-86fd-36ea7a3b241b"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Index(['No.', 'Grievance Text', 'Category', 'Severity'], dtype='object')\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "print(df.dtypes)"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "8Hc81pD2gBCu",
        "outputId": "24e45302-2b74-45e0-d23c-0ee4c3ad5713"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "No.                int64\n",
            "Grievance Text    object\n",
            "Category          object\n",
            "Severity          object\n",
            "dtype: object\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "df.info()"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "qpb4jlC7gKWP",
        "outputId": "e6fb2dd5-e1a9-4cac-e7fd-da64d9df132a"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "<class 'pandas.core.frame.DataFrame'>\n",
            "RangeIndex: 6105 entries, 0 to 6104\n",
            "Data columns (total 4 columns):\n",
            " #   Column          Non-Null Count  Dtype \n",
            "---  ------          --------------  ----- \n",
            " 0   No.             6105 non-null   int64 \n",
            " 1   Grievance Text  6105 non-null   object\n",
            " 2   Category        6105 non-null   object\n",
            " 3   Severity        6105 non-null   object\n",
            "dtypes: int64(1), object(3)\n",
            "memory usage: 190.9+ KB\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "print(df.describe())"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "GGCb634-gQOA",
        "outputId": "de749e79-eb78-4c57-8916-b969b569ce62"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "              No.\n",
            "count  6105.00000\n",
            "mean   3052.96036\n",
            "std    1762.52639\n",
            "min       1.00000\n",
            "25%    1527.00000\n",
            "50%    3053.00000\n",
            "75%    4579.00000\n",
            "max    6105.00000\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "df[\"text_length\"] = df[\"Grievance Text\"].str.len()\n",
        "\n",
        "df[\"word_count\"] = df[\"Grievance Text\"].str.split().str.len()\n",
        "\n",
        "print(df[[\"No.\", \"text_length\", \"word_count\"]].head(10))"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "yblaZ8aPgoNB",
        "outputId": "026108a4-b70c-457b-9704-cb563202230a"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "   No.  text_length  word_count\n",
            "0    1           43           7\n",
            "1    2          111          18\n",
            "2    3           49           7\n",
            "3    4          124          20\n",
            "4    5           47           9\n",
            "5    6           87          18\n",
            "6    7          177          27\n",
            "7    8          102          16\n",
            "8    9           57          10\n",
            "9   10          101          18\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "print(df[\"Category\"])\n",
        "\n",
        "print(df[\"Severity\"])"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "90OtdLMkgwKb",
        "outputId": "d186a142-abd8-4bdb-bf99-926479c17ab7"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "0        Healthcare\n",
            "1        Healthcare\n",
            "2        Healthcare\n",
            "3        Healthcare\n",
            "4        Healthcare\n",
            "           ...     \n",
            "6100    Electricity\n",
            "6101    Electricity\n",
            "6102    Electricity\n",
            "6103    Electricity\n",
            "6104    Electricity\n",
            "Name: Category, Length: 6105, dtype: object\n",
            "0         High\n",
            "1         High\n",
            "2          Low\n",
            "3       Medium\n",
            "4          Low\n",
            "         ...  \n",
            "6100    Medium\n",
            "6101       Low\n",
            "6102       Low\n",
            "6103    Medium\n",
            "6104      High\n",
            "Name: Severity, Length: 6105, dtype: object\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "print(df[[\"No.\", \"Category\", \"Severity\"]])"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "yuEmEy8hhHJU",
        "outputId": "da7d4c2c-bd11-4984-f75f-2c2e40834d04"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "       No.     Category Severity\n",
            "0        1   Healthcare     High\n",
            "1        2   Healthcare     High\n",
            "2        3   Healthcare      Low\n",
            "3        4   Healthcare   Medium\n",
            "4        5   Healthcare      Low\n",
            "...    ...          ...      ...\n",
            "6100  6101  Electricity   Medium\n",
            "6101  6102  Electricity      Low\n",
            "6102  6103  Electricity      Low\n",
            "6103  6104  Electricity   Medium\n",
            "6104  6105  Electricity     High\n",
            "\n",
            "[6105 rows x 3 columns]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "print(df.loc[0:4, [\"Grievance Text\", \"Category\", \"Severity\"]])"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "GOmtINnlhOh0",
        "outputId": "a5b6a156-03ab-4a04-ffb0-4bb94cf040dc"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "                                      Grievance Text    Category Severity\n",
            "0        সরকারি হাসপাতাল গুলো এত অপরিষ্কার আর নোংরা।  Healthcare     High\n",
            "1  মেডিসিন বিশেষজ্ঞ ডাঃ বসে না এসিস্ট্যান্ট দিয়ে ...  Healthcare     High\n",
            "2  রূপগঞ্জে মানুষ মারার কারখানা ইউ এস-বাংলা হাসপাতাল  Healthcare      Low\n",
            "3  সরকারি হাসপাতালগুলোর সমস্ত টেস্টের মেশিন গুলো ...  Healthcare   Medium\n",
            "4    সামান্য জ্বর আসলে এক হাজার নয়শত টাকার টেস্ট দয়  Healthcare      Low\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "print(df.iloc[0:5, 0:4])"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "Hs4YmxfYhVbF",
        "outputId": "5298b26f-6598-405d-95a1-f5483d62dff5"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "   No.                                     Grievance Text    Category Severity\n",
            "0    1        সরকারি হাসপাতাল গুলো এত অপরিষ্কার আর নোংরা।  Healthcare     High\n",
            "1    2  মেডিসিন বিশেষজ্ঞ ডাঃ বসে না এসিস্ট্যান্ট দিয়ে ...  Healthcare     High\n",
            "2    3  রূপগঞ্জে মানুষ মারার কারখানা ইউ এস-বাংলা হাসপাতাল  Healthcare      Low\n",
            "3    4  সরকারি হাসপাতালগুলোর সমস্ত টেস্টের মেশিন গুলো ...  Healthcare   Medium\n",
            "4    5    সামান্য জ্বর আসলে এক হাজার নয়শত টাকার টেস্ট দয়  Healthcare      Low\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "print(df[df[\"text_length\"] > 100])"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "Y2dLYyTshgwe",
        "outputId": "8ba1b6d2-3d00-4f81-db67-409df366a24b"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "       No.                                     Grievance Text     Category  \\\n",
            "1        2  মেডিসিন বিশেষজ্ঞ ডাঃ বসে না এসিস্ট্যান্ট দিয়ে ...   Healthcare   \n",
            "3        4  সরকারি হাসপাতালগুলোর সমস্ত টেস্টের মেশিন গুলো ...   Healthcare   \n",
            "6        7  মিটার কারা ক্রয় করে? কাদের লাভ?আপনারা কি জানেন...  Electricity   \n",
            "7        8  সবকিছু সমাধান একটাই প্রিপেইড মিটার স্থাপন করাব...  Electricity   \n",
            "9       10  ভাইরে সবচেয়ে বড় চোর মিটার রিডার আমার উঠছে সাঁই...  Electricity   \n",
            "...    ...                                                ...          ...   \n",
            "6084  6085  বিদ্যুতের টাকা দিতে দিতে একপর্যায়ে ধরে খাবারে...  Electricity   \n",
            "6086  6087  প্রতি ঘন্টায় ঘন্টায় বিদ্যুৎ চলে যায়, মানুষের ভ...  Electricity   \n",
            "6087  6088  তিন হাজার একশ টাকার বিল মাশাল্লাহ সাত হাজার। উ...  Electricity   \n",
            "6089  6090  পারমাণবিক চুল্লির বিদ্যুৎ কোথায় যাচ্ছে এত বিদ...  Electricity   \n",
            "6095  6096  বিদ্যুৎ না থাকলে বিল বেশি কেমনে আসে,,,,\\n যদি ...  Electricity   \n",
            "\n",
            "     Severity  text_length  word_count  \n",
            "1        High          111          18  \n",
            "3      Medium          124          20  \n",
            "6        High          177          27  \n",
            "7      Medium          102          16  \n",
            "9        High          101          18  \n",
            "...       ...          ...         ...  \n",
            "6084   Medium          208          36  \n",
            "6086   Medium          340          57  \n",
            "6087   Medium          113          19  \n",
            "6089     High          127          21  \n",
            "6095      Low          236          42  \n",
            "\n",
            "[3329 rows x 6 columns]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "print(df[df[\"Category\"] == \"Healthcare\"])"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "SEvOnjJZh2SR",
        "outputId": "2444abe7-7842-4dd4-a5f6-78723e011c33"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "       No.                                     Grievance Text    Category  \\\n",
            "0        1        সরকারি হাসপাতাল গুলো এত অপরিষ্কার আর নোংরা।  Healthcare   \n",
            "1        2  মেডিসিন বিশেষজ্ঞ ডাঃ বসে না এসিস্ট্যান্ট দিয়ে ...  Healthcare   \n",
            "2        3  রূপগঞ্জে মানুষ মারার কারখানা ইউ এস-বাংলা হাসপাতাল  Healthcare   \n",
            "3        4  সরকারি হাসপাতালগুলোর সমস্ত টেস্টের মেশিন গুলো ...  Healthcare   \n",
            "4        5    সামান্য জ্বর আসলে এক হাজার নয়শত টাকার টেস্ট দয়  Healthcare   \n",
            "...    ...                                                ...         ...   \n",
            "5921  5922  রাস্তাঘাটের পরিবেশের যে সবচেয়ে জরুরী হাসপাতাল...  Healthcare   \n",
            "5922  5923  চিকিৎসার মান উন্নত করা হোক,বারো ঘন্টা আউটডোর খ...  Healthcare   \n",
            "5923  5924  মেডিকেল এর ভেতরে টিক না করে বাহিরে সুন্দর করে ...  Healthcare   \n",
            "5924  5925  হসপিটালের ভিতরে ময়লা দুর্গন্ধ যা ভাবলে বমি আসে...  Healthcare   \n",
            "5925  5926  হাসপাতালে ওয়াডের বাথরুম গুলা দেখয়েন।প্লিজ মানু...  Healthcare   \n",
            "\n",
            "     Severity  text_length  word_count  \n",
            "0        High           43           7  \n",
            "1        High          111          18  \n",
            "2         Low           49           7  \n",
            "3      Medium          124          20  \n",
            "4         Low           47           9  \n",
            "...       ...          ...         ...  \n",
            "5921      Low           92          13  \n",
            "5922     High           59          10  \n",
            "5923     High          178          31  \n",
            "5924     High          119          19  \n",
            "5925   Medium           86          13  \n",
            "\n",
            "[1015 rows x 6 columns]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "print(df[\n",
        "    (df[\"text_length\"] > 100) &\n",
        "    (df[\"Severity\"] == \"High\")\n",
        "])"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "wKCIBTYHiAOS",
        "outputId": "b4c2eeb5-1090-48fa-d252-3e8fff35f791"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "       No.                                     Grievance Text     Category  \\\n",
            "1        2  মেডিসিন বিশেষজ্ঞ ডাঃ বসে না এসিস্ট্যান্ট দিয়ে ...   Healthcare   \n",
            "6        7  মিটার কারা ক্রয় করে? কাদের লাভ?আপনারা কি জানেন...  Electricity   \n",
            "9       10  ভাইরে সবচেয়ে বড় চোর মিটার রিডার আমার উঠছে সাঁই...  Electricity   \n",
            "11      12  গত চার মাস যাবত পাইপ ফে‌টে চব্বিশ ঘন্টা রাস্তা...        Water   \n",
            "12      13  আমাদের নুরেরচালা ভাটারা নবধারা স্কুল রোড দের ম...        Water   \n",
            "...    ...                                                ...          ...   \n",
            "6052  6053  নব্বই মুসলমানদের দেশে ভেজাল খাদ্যে প্রতিবছর মা...         Food   \n",
            "6057  6058  বিটি আই বিল্ডিং এর পিছনে লাকি ট্রেডিং এর গলি ব...        Water   \n",
            "6067  6068  ময়লার ঝুড়ি বিতরণ করে লাভ নাই পরিচ্ছন্নতাকর্ম...        Waste   \n",
            "6070  6071  হিলি তে সারাদিনে দুই ঘন্টা ও বিদ্যুৎ থাকে না, ...  Electricity   \n",
            "6089  6090  পারমাণবিক চুল্লির বিদ্যুৎ কোথায় যাচ্ছে এত বিদ...  Electricity   \n",
            "\n",
            "     Severity  text_length  word_count  \n",
            "1        High          111          18  \n",
            "6        High          177          27  \n",
            "9        High          101          18  \n",
            "11       High          134          21  \n",
            "12       High          123          21  \n",
            "...       ...          ...         ...  \n",
            "6052     High          166          27  \n",
            "6057     High          332          60  \n",
            "6067     High          137          24  \n",
            "6070     High          134          27  \n",
            "6089     High          127          21  \n",
            "\n",
            "[992 rows x 6 columns]\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "print(df.sort_values(by=\"text_length\").head(10))\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "vvu3qyU0iGc6",
        "outputId": "8116679e-207f-49a3-f66b-30eb46a23039"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "       No.        Grievance Text Category Severity  text_length  word_count\n",
            "4277  4278              পানি চাই    Water   Medium            8           2\n",
            "4506  4507         পানি নাই কেন?    Water   Medium           13           3\n",
            "2873  2874     বয়কট ওরশ বিরিয়ানি     Food   Medium           17           3\n",
            "2253  2254    ঢাকা পরিষ্কার করুন    Waste      Low           18           3\n",
            "1985  1986    ঢাকা পরিষ্কার করুন    Waste      Low           18           3\n",
            "4079  4080    পানি কিনে নেবে কেন    Water     High           18           4\n",
            "378    379   পানি কত দিনে পাবো ?    Water      Low           19           5\n",
            "4102  4103  ওয়াসার পানি ভালো না    Water     High           20           4\n",
            "1186  1187  ওয়াসার পানি সুপেয় নয়    Water     High           20           4\n",
            "4550  4551  পানির দাম কমানো উচিত    Water      Low           20           4\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "print(df.sort_values(by=\"text_length\", ascending=False).head(10))"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "SExDNgLOicTs",
        "outputId": "14a22687-072b-48a7-89ad-29d9e8571fa4"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "       No.                                     Grievance Text  \\\n",
            "3243  3244  কাচপুর থেকে ভুলতা গাউছিয়া পর্যন্ত রাস্তার মাখা...   \n",
            "4954  4955  মূলত গোল চত্বর টা বন্ধ করে দিয়ে ব্রিজের সামন ...   \n",
            "4904  4905  মূলত গোল চত্বর টা বন্ধ করে দিয়ে ব্রিজের সামন ...   \n",
            "2084  2085  ফেনী সদরে কিছু নার্স এর সিন্ডিকেট আছে তাদের পর...   \n",
            "1855  1856  ফেনী সদরে কিছু নার্স এর সিন্ডিকেট আছে তাদের পর...   \n",
            "3891  3892  সরকারি মেডিকেল কলেজে স্ট্রেচারের ব্যবসা কেন হয়...   \n",
            "2214  2215  এই ফ্যাক্টরিতে পুলিশ এসে অনেক দ্রব্য জব্দ করেছ...   \n",
            "1631  1632  গাজীপুর সাফারি পার্কে মোরগ পোলাও দুইশত টাকা কর...   \n",
            "4393  4394  পুরো কদমতলী জুড়ে অবৈধ টেম্পু স্ট্যান্ড অটো স্...   \n",
            "2081  2082  এই হাসপাতাল গরু ঘরের থেকে খারাপ,\\n এখানে রান্ন...   \n",
            "\n",
            "              Category Severity  text_length  word_count  \n",
            "3243  Road & Transport      Low          762         115  \n",
            "4954  Road & Transport     High          759         125  \n",
            "4904  Road & Transport     High          759         125  \n",
            "2084        Healthcare     High          710         108  \n",
            "1855        Healthcare     High          710         108  \n",
            "3891        Healthcare     High          652         106  \n",
            "2214              Food      Low          624         110  \n",
            "1631              Food      Low          617         108  \n",
            "4393  Road & Transport   Medium          592          98  \n",
            "2081        Healthcare     High          584         104  \n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "top_10 = df.nlargest(10, \"text_length\")\n",
        "\n",
        "print(top_10)"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "Q5mWZ_H_iksl",
        "outputId": "8a978451-0fe1-409d-8840-8de804152199"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "       No.                                     Grievance Text  \\\n",
            "3243  3244  কাচপুর থেকে ভুলতা গাউছিয়া পর্যন্ত রাস্তার মাখা...   \n",
            "4904  4905  মূলত গোল চত্বর টা বন্ধ করে দিয়ে ব্রিজের সামন ...   \n",
            "4954  4955  মূলত গোল চত্বর টা বন্ধ করে দিয়ে ব্রিজের সামন ...   \n",
            "1855  1856  ফেনী সদরে কিছু নার্স এর সিন্ডিকেট আছে তাদের পর...   \n",
            "2084  2085  ফেনী সদরে কিছু নার্স এর সিন্ডিকেট আছে তাদের পর...   \n",
            "3891  3892  সরকারি মেডিকেল কলেজে স্ট্রেচারের ব্যবসা কেন হয়...   \n",
            "2214  2215  এই ফ্যাক্টরিতে পুলিশ এসে অনেক দ্রব্য জব্দ করেছ...   \n",
            "1631  1632  গাজীপুর সাফারি পার্কে মোরগ পোলাও দুইশত টাকা কর...   \n",
            "4393  4394  পুরো কদমতলী জুড়ে অবৈধ টেম্পু স্ট্যান্ড অটো স্...   \n",
            "2081  2082  এই হাসপাতাল গরু ঘরের থেকে খারাপ,\\n এখানে রান্ন...   \n",
            "\n",
            "              Category Severity  text_length  word_count  \n",
            "3243  Road & Transport      Low          762         115  \n",
            "4904  Road & Transport     High          759         125  \n",
            "4954  Road & Transport     High          759         125  \n",
            "1855        Healthcare     High          710         108  \n",
            "2084        Healthcare     High          710         108  \n",
            "3891        Healthcare     High          652         106  \n",
            "2214              Food      Low          624         110  \n",
            "1631              Food      Low          617         108  \n",
            "4393  Road & Transport   Medium          592          98  \n",
            "2081        Healthcare     High          584         104  \n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "print(\"Average text length:\", df[\"text_length\"].mean())\n",
        "\n",
        "print(\"Median text length:\", df[\"text_length\"].median())"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "C4ns3f2riqpd",
        "outputId": "8daa3237-28c9-414f-e1d4-6950cf5cc306"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Average text length: 125.77919737919738\n",
            "Median text length: 106.0\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "print(\"Maximum text length:\", df[\"text_length\"].max())\n",
        "\n",
        "print(\"Minimum text length:\", df[\"text_length\"].min())"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "W68guLmtixIG",
        "outputId": "fe7cfecb-5831-4f65-debe-c07320564a51"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Maximum text length: 762\n",
            "Minimum text length: 8\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "print(df[\"Category\"].value_counts())"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "HMl9ipPli4_n",
        "outputId": "6990faa9-5691-405f-fb3c-764fe174f102"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Category\n",
            "Road & Transport    1061\n",
            "Food                1036\n",
            "Waste               1015\n",
            "Healthcare          1015\n",
            "Electricity         1007\n",
            "Water                971\n",
            "Name: count, dtype: int64\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "print(df.groupby(\"Category\")[\"text_length\"].mean())"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "k8tp418ti_of",
        "outputId": "9a3ffd68-198e-498c-f61e-58f5c52d4d4f"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Category\n",
            "Electricity         123.676266\n",
            "Food                141.393822\n",
            "Healthcare          138.741872\n",
            "Road & Transport    131.405278\n",
            "Waste               111.639409\n",
            "Water               106.383110\n",
            "Name: text_length, dtype: float64\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [],
      "metadata": {
        "id": "6wdREVZtjFDY"
      },
      "execution_count": null,
      "outputs": []
    }
  ]
}