import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(layout='wide',page_title='StartUp Analysis')

df=pd.read_csv('startup_cleaned.csv')
df['date']=pd.to_datetime(df['date'], errors='coerce')
df['year'] = df['date'].dt.year
df['month']=df['date'].dt.month
  

def load_overall_analysis():
    st.title('Overall Analysis')

    col1,col2,col3,col4=st.columns(4)
    with col1:
        #total investment amount
        total=round(df['amount'].sum())
        st.metric('Total-fund', total,'Cr')

    with col2:
         # max amount infused in a startup
        max_funding=df.groupby('startup')['amount'].max().sort_values(ascending=False).head(1).values[0]
        st.metric('Max-fund', max_funding,'Cr')

    with col3:
         # avg amount infused in a startup
        avg_funding=df.groupby('startup')['amount'].sum().mean()
        st.metric('Avg-fund' , str(round(avg_funding)) + 'Cr')

    with col4:
         # Total no of startup
        no_startup=df['startup'].nunique()
        st.metric('Funded startups' , str(no_startup) )



    col5, col6=st.columns(2)
    with col5:
        st.header('Month on Month graph')
        selected_option=st.selectbox('select Type', ['Total', 'Count'])
        if selected_option=='Total':
            temp_df=df.groupby(['year','month'])['amount'].sum().reset_index()
        else:
            temp_df=df.groupby(['year','month'])['amount'].count().reset_index()

        temp_df['x-axis']=temp_df['month'].astype('str') +'-'+temp_df['year'].astype('str')
        # using matplot for MoM investment in bar chart
        st.subheader('Month on month investment bar chart')
        fig4, ax4=plt.subplots(figsize=(18, 8))
        ax4.plot(temp_df['x-axis'], temp_df['amount'])
        # Rotate x-axis labels to prevent overlap
        plt.xticks(rotation = 'vertical')
        st.pyplot(fig4)


    with col6:
        st.subheader("Top Sectors")
        select_type_pie = st.selectbox("select type" , ['Top-5' , 'Top-8' , "Top-10"])
        if select_type_pie == "Top-5":
            top_5 = round(df.groupby(df['vertical'])['amount'].sum().sort_values(ascending=False).head(5))
            fig , ax = plt.subplots()
            ax.pie(top_5 , labels = top_5.index , autopct='%1.2f%%') # type: ignore # type: ignore
            st.pyplot(fig)
        elif select_type_pie == "Top-8":
            top_8 = round(df.groupby(df['vertical'])['amount'].sum().sort_values(ascending=False).head(8))
            fig , ax = plt.subplots()
            ax.pie(top_8 , labels = top_8.index , autopct='%1.2f%%') # type: ignore
            st.pyplot(fig)
        else :
            top_10 = round(df.groupby(df['vertical'])['amount'].sum().sort_values(ascending=False).head(10))
            fig , ax = plt.subplots()
            ax.pie(top_10 , labels = top_10.index , autopct='%1.2f%%') # type: ignore
            st.pyplot(fig)


    col7 , col8 = st.columns(2)
    with col7:
        st.subheader("Top Investor")
        top_investor = df.groupby(df['investors'])['amount'].sum().sort_values(ascending=False).head(5)
        fig , ax = plt.subplots()
        ax.bar(top_investor.index , top_investor.values) # type: ignore
        plt.xticks(rotation = 'vertical')
        st.pyplot(fig)
    with col8:
        st.subheader("top 5 City With Big Investment")
        h = round(df.groupby(df['city'])['amount'].sum().sort_values(ascending=False).head(5))
        fig , ax = plt.subplots()
        ax.bar(h.index , h.values) # type: ignore
        st.pyplot(fig)


# options-> btn1
def startup(s_name):
    st.title("Startup Analysis")
    st.subheader(s_name)
    col1 , col2 , col3 , col4= st.columns(4)
    with col1:
        s_city = str(df[df['startup'] == s_name]["city"].values[0])
        st.metric('City' , s_city)
    with col2:
        s_year = str(df[df['startup'] == s_name]["year"].values[0])
        st.metric("Year" , s_year)
    with col3:
        s_month = str(df[df['startup'] == s_name]["month"].values[0])
        st.metric("Month" , s_month)
    with col4:
        s_verti = str(df[df['startup'] == s_name]["subvertical"].values[0])
        st.metric("Vertical" , s_verti)





# options-> btn2
def load_investor_details(investor):
    st.title(investor)

    #load the recent 5 investments of the investor
    last5_df=df[df['investors'].str.contains(investor)].head()[['date','startup','vertical','city','round','amount']]
    st.subheader('Most Recent Investments')
    st.dataframe(last5_df)

    # biggest investments
    big_series=df[df['investors'].str.contains(investor)].groupby('startup')['amount'].sum().sort_values(ascending=False).head()
    st.subheader('Biggest Investments')
    st.dataframe(big_series)



    col1, col2 = st.columns(2)
    with col1:
        big_series=df[df['investors'].str.contains(investor)].groupby('startup')['amount'].sum().sort_values(ascending=False).head()
        # using matplot for biggest investment in bar chart
        st.subheader('Biggest Investments bar chart')
        fig, ax=plt.subplots()
        ax.bar(big_series.index, big_series.values)
        st.pyplot(fig)

    with col2:
        vertical_series=df[df['investors'].str.contains(investor)].groupby('vertical')['amount'].sum().head()
        # using matplot for invested Sectors in pie chart
        st.subheader('Biggest invested sector')
        fig1, ax1=plt.subplots()
        ax1.pie(vertical_series, labels=vertical_series.index, autopct='%0.1f%%')
        st.pyplot(fig1)



    col3, col4 = st.columns(2)
    with col3:
        round_series=df[df['investors'].str.contains(investor)].groupby('round')['amount'].sum().sort_values(ascending=False).head()
        # using matplot for investment stages in bar chart
        st.subheader('Investments Stage pie chart')
        fig2, ax2=plt.subplots()
        ax2.pie(round_series, labels=round_series.index, autopct='%0.1f%%')
        st.pyplot(fig2)

    with col4:
        city_series=df[df['investors'].str.contains(investor)].groupby('city')['amount'].sum().head()
        # using matplot for invested City in pie chart
        st.subheader('Invested city')
        fig3, ax3=plt.subplots()
        ax3.pie(city_series, labels=city_series.index, autopct='%0.1f%%')
        st.pyplot(fig3)








    #df['date'] = pd.to_datetime(df['date'], errors='coerce')  # convert to datetime
    yoy_series = df[df['investors'].str.contains(investor)].groupby('year')['amount'].sum()
    # using matplot for invested City in pie chart
    st.subheader('Year on Year Investment')
    fig4, ax4 = plt.subplots()
    ax4.plot(yoy_series.index, yoy_series.values)
    plt.xticks(rotation = 'vertical')
    st.pyplot(fig4)




st.sidebar.title("Startup Funding Anaylsis")
option=st.sidebar.selectbox('Select',['Overall Analysis','StartUp','Investor'])

if option=='Overall Analysis':
    load_overall_analysis()

elif option=='StartUp':
    startup_name=st.sidebar.selectbox('Select StartUp',sorted(df['startup'].unique().tolist()))
    btn1=st.sidebar.button('Find StartUp Details')

    if btn1:
        startup(startup_name)

else:
    selected_investor=st.sidebar.selectbox('Select StartUp', sorted(set(df['investors'].str.split(',').sum())))
    btn2=st.sidebar.button('Find Investor Detailsb ')
 
    if btn2:
        load_investor_details(selected_investor)
